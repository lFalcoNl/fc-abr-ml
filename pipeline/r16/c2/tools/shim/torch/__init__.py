"""Analysis-only numpy stand-in for the few torch calls fcabr.forecaster.QuantileNet makes (float32 MLP)."""
import contextlib
import numpy as _np
def from_numpy(a): return _np.asarray(a)
def as_tensor(a, dtype=None): return _np.asarray(a, dtype=_np.float32)
float32 = _np.float32
@contextlib.contextmanager
def no_grad(): yield
class _T(_np.ndarray):
    def numpy(self): return _np.asarray(self)
class nn:
    class functional:
        @staticmethod
        def linear(h, w, b): return (_np.asarray(h, _np.float32) @ _np.asarray(w, _np.float32).T + b).astype(_np.float32).view(_T)
def relu(h): return _np.maximum(h, 0).view(_T)
