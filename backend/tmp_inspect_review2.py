import importlib, traceback, pathlib
print('ON DISK:')
print(pathlib.Path('app/api/review_api.py').read_text())
print('\nIMPORTING MODULE...')
try:
    m = importlib.import_module('app.api.review_api')
    print('MODULE FILE:', getattr(m,'__file__',None))
    print('GLOBAL KEYS:', [k for k in m.__dict__.keys() if not k.startswith('__')])
    print('ROUTER:', m.__dict__.get('router'))
except Exception:
    traceback.print_exc()
