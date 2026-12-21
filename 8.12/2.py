import logging
import json
import sys

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record={
            'timestamp': self.formatTime(record),
            'level': record.levelname,
            'logger': record.name,
            'message': record.getMessage(),
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno,
        }
handler=logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter)
logger=logging.getLogger('my_app')
logger.addHandler(handler)
logger.setLevel(logging.INFO)
logger.info("Заказ создан", extra={'order_id': 42, 'user': 'alice'})
