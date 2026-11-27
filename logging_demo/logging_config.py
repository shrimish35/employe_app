import logging
from contextvars import ContextVar
from pathlib import Path

trace_id_var = ContextVar("trace_id", default="-")


class TraceFilter(logging.Filter):
    def filter(self, record):
        record.trace_id = trace_id_var.get()
        return True


logger = logging.getLogger("employee_demo")
logger.setLevel(logging.DEBUG)
logger.propagate = False
if not logger.handlers:
    handler = logging.FileHandler(Path(__file__).with_name("application.log"))
    handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | TraceID=%(trace_id)s | %(filename)s | %(message)s"))
    handler.addFilter(TraceFilter())
    logger.addHandler(handler)