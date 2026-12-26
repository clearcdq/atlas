"""离线组装并核对独立 Pages 仓库。仅交付目录的 verify.py 是只读复核入口。"""
import argparse
from hashlib import sha256
from html.parser import HTMLParser
import gzip
from io import BytesIO
import json
from pathlib import Path
import re
import shutil
import stat
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo


SOURCE = Path(__file__).resolve()
ROOT = SOURCE.parent.parent
WORKFLOW = '.github/workflows/pages.yml'
MAX_SITE = 1_000_000_000
MAX_FILE = 100 * 1024 ** 2
MAX_RAW = 128 * 1024 ** 2
ASSET = re.compile(r'assets/[a-zA-Z0-9_-]+-[a-zA-Z0-9_-]{6,64}\.(js|css)')
PACK = re.compile(r'packs/[a-z0-9-]+\.bin')
AUX = {'verify.py', 'README.md', '.gitattributes', WORKFLOW}
LICENSES = {'city': 'CC BY 4.0', 'country': 'CC BY-SA 4.0', 'asn': 'CC BY-SA 4.0',
            'dbCountry': 'CC BY 4.0', 'dbAsn': 'CC BY 4.0'}
README = """# Atlas · GitHub Pages 静态站

仅 site/ 内容交给 Pages。先核实 site/NOTICE.txt、各数据来源、公开权限和仓库可见性。
本目录为独立仓库输入，保留全部文件和 .github/workflows/pages.yml，勿混入其他工程或原始数据。

1. 在此目录运行 python -I verify.py 并核对 inventory_sha256 与单独保存的审核记录。
2. 用 python -m http.server 8080 --bind 127.0.0.1 --directory site 检查静态页面。
3. 获准后将完整目录提交到独立仓库，Settings → Pages 选择 GitHub Actions。
4. 在 Actions → Atlas Pages 手工选择默认分支，输入已批准的 inventory.json 小写 SHA-256 并确认许可。
5. 核对部署输出网址、子路径刷新、双栈查询、来源说明和下载。如需回退，恢复已确认的前版完整文件集，再次手动验证与发布。

实际访问网站不需要 Python。DNS 及在线服务请求会与相应服务方通信。
"""


def require(valid, message):
    if not valid:
        raise ValueError(message)


def plain(path, *, directory=False):
    # Windows 目录联接和重解析点即使看似普通目录也不能跟随。
    entry = path.lstat()
    require(not getattr(entry, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
            f'拒绝重解析点 {path.name}')
    if directory:
        require(stat.S_ISDIR(entry.st_mode) and path.absolute() == path.resolve(strict=True),
                f'拒绝链接或重定向目录 {path.name}')
    else:
        require(stat.S_ISREG(entry.st_mode) and entry.st_nlink == 1, f'拒绝链接或非常规文件 {path.name}')
    return entry.st_size


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), 'JSON 键重复')
    return obj


def metadata(data):
    return {'bytes': len(data), 'sha256': sha256(data).hexdigest()}


def checksum(path):
    plain(path)
    with path.open('rb') as stream:
        digest = sha256()
        for chunk in iter(lambda: stream.read(1024 ** 2), b''):
            digest.update(chunk)
        return digest.hexdigest()


def read(path):
    size = plain(path)
    require(0 < size < MAX_FILE, f'文件为空或达到 100 MiB {path.name}')
    data = path.read_bytes()
    require(len(data) == size, f'读取期间文件变化 {path.name}')
    return data


def names(path):
    plain(path, directory=True)
    return {entry.name for entry in path.iterdir()}


def allowed_files(root, include_ui, include_data):
    # 仅按已知目录一层一层收集，未核实的目录不递归。
    files, dirs, seen = set(), {}, set()
    if include_ui:
        files.add('index.html')
        dirs['assets'] = ASSET
    if include_data:
        files.update(('catalog.json', 'NOTICE.txt'))
        dirs['packs'] = PACK
    require(names(root) == files | set(dirs), f'根文件集异常 {root.name}')
    for folder, pattern in dirs.items():
        for item in names(root / folder):
            key = f'{folder}/{item}'
            require(len(key) < 180 and pattern.fullmatch(key) and key.casefold() not in seen and
                    not re.fullmatch(r'con|prn|aux|nul|com[1-9]|lpt[1-9]', item.split('.')[0], re.I),
                    f'不允许的路径 {key}')
            seen.add(key.casefold())
            files.add(key)
    total = 0
    for key in files:
        size = plain(root / key)
        require(0 < size < MAX_FILE, f'文件为空或达到 100 MiB {key}')
        total += size
        require(total < MAX_SITE, '站点达到 1 GB')
    return files


class Entry(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = set()

    def handle_starttag(self, tag, attrs):
        require(tag != 'base', '入口禁止改变基址')
        for name, value in attrs:
            if name not in ('src', 'href') or not value:
                continue
            if tag == 'link' and value.startswith('data:image/'):
                continue
            require(value.startswith('./') and ASSET.fullmatch(value[2:]), f'入口须使用项目相对资源 {value}')
            self.refs.add(value[2:])


def references(catalog):
    require(set(catalog) <= {'schema', 'version', 'extra', 'networks', 'storage', 'asBuckets', 'asns', 'china'},
            '目录含未审核字段')
    require(catalog.get('schema') == 1 and isinstance(catalog.get('version'), str) and catalog['version'].strip()
            and isinstance(catalog.get('networks'), list), '目录版本或网络清单异常')
    extra = catalog['extra']
    require(set(extra) <= {'schema', 'sources', 'country_labels', 'indexes', 'groups', 'lock_sha256', 'report_sha256'},
            '补充清单含未审核字段')
    require(extra['schema'] == 2 and set(extra['indexes']) == set(LICENSES) | {'organizations'} and
            set(extra['groups']) == {'country', 'city'} and extra['country_labels']['labels'], '补充库或索引结构异常')
    sources = extra['sources']
    require(len(sources) == len(LICENSES) and {s['id']: s['license'] for s in sources} == LICENSES,
            '五库的来源或许可与预期不符')
    refs = {}

    # 一并发现索引、地区清单、云网络等不同深度的二进制引用，重复引用只接受完全相同的摘要。
    def visit(obj):
        if isinstance(obj, dict):
            if 'path' in obj:
                key = obj['path']
                require(isinstance(key, str) and PACK.fullmatch(key) and type(obj['bytes']) is int and
                        obj['bytes'] > 0 and re.fullmatch('[a-f0-9]{64}', obj['sha256']), '分片描述无效')
                ref = {'bytes': obj['bytes'], 'sha256': obj['sha256']}
                require(refs.setdefault(key, ref) == ref, f'分片引用冲突 {key}')
            for value in obj.values():
                visit(value)
        elif isinstance(obj, list):
            for value in obj:
                visit(value)
    visit(catalog)
    require(refs, '没有分片引用')
    return refs


def inventory(repo):
    site = repo / 'site'
    paths = allowed_files(site, True, True)
    index = Entry()
    index.feed(read(site / 'index.html').decode('utf-8'))
    index.close()
    require(index.refs <= paths and all(any(k.endswith(ext) for k in index.refs) for ext in ('.js', '.css')),
            '入口缺少 JS 或 CSS 资源')
    # Vite 可将懒加载模块写进 JS 依赖表。未被入口或已引用资源提及的文件不得打包。
    remaining = {name for name in paths if name.startswith('assets/')} - index.refs
    linked = set(index.refs)
    while linked and remaining:
        chunk = read(site / linked.pop())
        more = {name for name in remaining if name.split('/')[-1].encode('ascii') in chunk}
        linked.update(more)
        remaining.difference_update(more)
    require(not remaining, '存在未引用的前端资源')
    notice = read(site / 'NOTICE.txt').decode('utf-8')
    require(all(t in notice for t in ('IPLocate', 'DB-IP', *set(LICENSES.values()))), '署名或许可缺失')
    catalog = json.loads(read(site / 'catalog.json'), object_pairs_hook=unique)
    refs = references(catalog)
    require({k for k in paths if k.startswith('packs/')} == set(refs), '存在未登记或缺失的分片')
    files = {key: metadata(read(repo / key)) for key in AUX}
    for key in sorted(paths):
        raw = read(site / key)
        item = metadata(raw)
        if key in refs:
            require(item == refs[key], f'分片大小或摘要错误 {key}')
            # 读取到末尾会验证 gzip 尾部 CRC 和长度，限制解压上限以免异常压缩内容耗尽内存。
            with gzip.GzipFile(fileobj=BytesIO(raw)) as stream:
                require(0 < len(stream.read(MAX_RAW + 1)) <= MAX_RAW, f'解压大小异常 {key}')
        elif key.startswith('assets/') or key == 'index.html':
            require(not any(marker in raw for marker in (b'sourceMappingURL=', b'/api/dns/resolve',
                        b'127.0.0.1:4178', b'localhost:4178', b'data/atlas/')), f'站点含源映射或本机服务依赖 {key}')
        files['site/' + key] = item
    return {'format': 'atlas-pages-v1', 'version': catalog['version'], 'files': files}


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':')).encode('ascii')


def verify_repo(repo, expected=None, *, checkout=False):
    entries = names(repo)
    if checkout:
        entries.discard('.git')
    require(entries == {'README.md', 'site', 'inventory.json', '.gitattributes', '.github', 'verify.py'} and
            names(repo / '.github') == {'workflows'} and names(repo / '.github/workflows') == {'pages.yml'},
            '交付目录含未登记文件或缺少必要文件')
    manifest = read(repo / 'inventory.json')
    fingerprint = sha256(manifest).hexdigest()
    require(expected is None or expected == fingerprint, '清单 SHA-256 与审核值不符')
    current = inventory(repo)
    require(canonical(current) == manifest, '逐文件核对失败，请勿覆盖已被修改的目录')
    site = [item['bytes'] for name, item in current['files'].items() if name.startswith('site/')]
    return {'inventory_sha256': fingerprint, 'version': current['version'], 'site_files': len(site),
            'site_bytes': sum(site), 'max_file_bytes': max(site)}


def zip_files(repo):
    files = json.loads(read(repo / 'inventory.json'), object_pairs_hook=unique)['files']
    files['inventory.json'] = metadata(read(repo / 'inventory.json'))
    return files


def verify(repo, archive):
    result = verify_repo(repo)
    files = zip_files(repo)
    plain(archive)
    with ZipFile(archive) as z:
        require(sorted(z.namelist()) == sorted(files), 'ZIP 目录文件集不符或路径重名')
        for entry in z.infolist():
            item = files[entry.filename]
            require(entry.file_size == item['bytes'] and stat.S_ISREG(entry.external_attr >> 16)
                    and metadata(z.read(entry)) == item, f'ZIP 内容或属性不符 {entry.filename}')
    return dict(result, zip_sha256=checksum(archive), zip_bytes=archive.stat().st_size)


def stage(tmp, ui, data):
    repo, archive = tmp / 'delivery', tmp / 'atlas-pages.zip'
    site = repo / 'site'
    (site / 'assets').mkdir(parents=True)
    (site / 'packs').mkdir()
    (repo / '.github/workflows').mkdir(parents=True)
    total = 0
    for source in (ui, data):
        for key in sorted(allowed_files(source, source == ui, source == data)):
            content = read(source / key)
            total += len(content)
            require(total < MAX_SITE, '站点达到 1 GB')
            (site / key).write_bytes(content)
    (repo / WORKFLOW).write_bytes(read(SOURCE.with_name('pages-manual.yml.example')))
    (repo / 'verify.py').write_bytes(read(SOURCE))
    (repo / 'README.md').write_bytes(README.encode('utf-8'))
    (repo / '.gitattributes').write_bytes(b'* -text\n')
    (repo / 'inventory.json').write_bytes(canonical(inventory(repo)))
    # 固定 ZIP 时间和路径排序。分片本身已压缩，按原字节存储。
    with ZipFile(archive, 'x') as z:
        for key in sorted(zip_files(repo)):
            entry = ZipInfo(key, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | 0o644) << 16
            entry.compress_type = ZIP_STORED if key.endswith('.bin') else ZIP_DEFLATED
            z.writestr(entry, read(repo / key))
    return verify(repo, archive)


def pack(base):
    plain(base, directory=True)
    repo, archive, tmp = base / 'delivery', base / 'atlas-pages.zip', base / '.bundle-stage'
    # 同一时刻只可有一个写入者。异常中断后保留暂存供检查，拒绝替换不完整的旧交付。
    tmp.mkdir()
    old = tmp / 'previous'
    can_cleanup = True
    try:
        result = stage(tmp, ROOT / 'apps/website/pages/dist', base / 'prepared')
        existing = names(base)
        if repo.name in existing or archive.name in existing:
            current = verify(repo, archive)
            if current == result:
                return dict(result, changed=False)
            backup = base / 'archives'
            backup.mkdir(exist_ok=True)
            plain(backup, directory=True)
            saved = backup / (current['zip_sha256'] + '.zip')
            if not saved.exists():
                with saved.open('xb') as out, archive.open('rb') as src:
                    shutil.copyfileobj(src, out)
            require(checksum(saved) == current['zip_sha256'], '旧包备份不符，取消更新')
            result['previous_zip'] = saved.name
        old.mkdir()
        can_cleanup = False
        try:
            for target in (repo, archive):
                if target.name in existing:
                    target.rename(old / target.name)
                (tmp / target.name).rename(target)
        except BaseException:
            # 任一替换失败时，先移回刚刚升级的文件，再恢复旧目录和旧包。
            for target in (archive, repo):
                if not (tmp / target.name).exists():
                    target.rename(tmp / target.name)
                if (old / target.name).exists():
                    (old / target.name).rename(target)
            can_cleanup = True
            raise
        can_cleanup = True
        return dict(result, changed=True)
    finally:
        # 仅安全替换后或回退完整时清理本次生成的暂存。回退本身失败则保留旧文件。
        if can_cleanup:
            shutil.rmtree(tmp)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    standalone = SOURCE.name == 'verify.py'
    if standalone:
        parser.add_argument('--expected', help='单独记录的 inventory.json 小写 SHA-256')
    else:
        parser.add_argument('action', choices=('pack', 'verify'))
    args = parser.parse_args()
    action = 'verify' if standalone else args.action
    try:
        if standalone:
            result = verify_repo(SOURCE.parent, args.expected, checkout=True)
        else:
            base = ROOT / 'data/pages'
            plain(base, directory=True)
            result = pack(base) if action == 'pack' else verify(base / 'delivery', base / 'atlas-pages.zip')
    except Exception as exc:
        print(json.dumps({'action': action, 'status': 'failed', 'reason': str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps({'action': action, 'status': 'ok', **result}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
