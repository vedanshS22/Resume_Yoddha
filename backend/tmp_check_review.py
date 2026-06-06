import importlib, traceback
try:
    m = importlib.import_module('app.api.review_api')
    print('OK', getattr(m, '__file__', None))
    print('HAS_ROUTER', hasattr(m, 'router'))
    print('DIR', [x for x in dir(m) if not x.startswith('__')])
except Exception:
    traceback.print_exc()
