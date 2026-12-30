"""예전 문서 주소(/dotbugi/…)를 새 주소(/dotboogi/…)로 넘겨주는 페이지를 만든다.

쓰는 법: python3 build.py <dotboogi 저장소의 docs 폴더>...
"""
import pathlib
import sys

PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Dotboogi</title>
<link rel="canonical" href="https://hs-shell.github.io{new}">
<meta http-equiv="refresh" content="1; url={new}">
<script>location.replace('{new}' + location.search + location.hash)</script>
<p>This page has moved to <a href="{new}">hs-shell.github.io{new}</a>.</p>
</html>
"""
# 아래 목록에 없는 주소는 404 페이지가 같은 경로로 넘긴다
NOT_FOUND = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Not found</title>
<p>Page not found. <a href="/dotboogi/">Go to Dotboogi</a></p>
<script>
  if (/^\\/dotbugi(\\/|$)/.test(location.pathname))
    location.replace(location.pathname.replace('/dotbugi', '/dotboogi') + location.search + location.hash);
</script>
</html>
"""

root = pathlib.Path(__file__).parent
pages = {''}
for docs in map(pathlib.Path, sys.argv[1:]):
    for md in docs.rglob('*.md'):
        path = md.relative_to(docs).with_suffix('')
        if any(part.startswith('.') or part in ('node_modules', 'public') for part in path.parts):
            continue
        pages.add('' if str(path) == 'index' else str(path).removesuffix('index') if path.name == 'index' else str(path))
for page in sorted(pages):
    html = PAGE.format(new=f'/dotboogi/{page}')
    # 확장자가 있는 주소와 없는 주소 모두 GitHub Pages 가 이 파일로 연다
    target = root / 'dotbugi' / (page + 'index.html' if page == '' or page.endswith('/') else page + '.html')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html)
(root / '404.html').write_text(NOT_FOUND)
(root / '.nojekyll').touch()
print(len(pages), 'pages')
