# Puts index.html (the app's screen) inside the iPhone and Android projects.
import pathlib, zipfile
zipfile.ZipFile('phone-projects.zip').extractall('.')
root = pathlib.Path('BuddyPhoneApp')
page = pathlib.Path('index.html').read_text(encoding='utf-8')
start = "<script>\n'use strict';"
assert page.count(start) == 1, 'Could not find the start of the app script in index.html'
page = page.replace(start, '<script src="native.js"></script>\n' + start)
for folder in ('www', 'ios/App/App/public', 'android/app/src/main/assets/public'):
    (root / folder / 'index.html').write_text(page, encoding='utf-8')
print('Ready to build')
