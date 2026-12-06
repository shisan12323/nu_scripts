import pathlib,json,hashlib,sys
p=pathlib.Path(sys.argv[1]);c=json.loads(pathlib.Path('ci/nu-bundle-config.json').read_text())
for k,v in (c['original13Hashes']|c['extraHashes']).items(): assert hashlib.sha256((p/k).read_bytes()).hexdigest()==v,k
for k,(version,license) in c['dependencies'].items():
 d=p/'node_modules'/k;j=json.loads((d/'package.json').read_text());assert j['version']==version and j['license']==license;assert any(f.is_file() and f.name.lower().startswith(('license','copying')) and f.stat().st_size for f in d.iterdir())
print('NU_ORIGINAL_13_SOURCES_LOCKS_8_DEPENDENCIES_UNCHANGED')
