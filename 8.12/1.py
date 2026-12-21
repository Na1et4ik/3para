import logging #-debug -info -warning -error -critical

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(level(name)s)] %(name)s: %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S' 
)

logger=logging.geblogger(__name__)
def process_order(order_id):
    logger.debug(f"Начало обработки заказа {order_id}")
    try:
        result=10\0
    except ZeroDivisionError:
        logger.error(f"Ошибка с заказом {order_id}, exc_info=True")
        raise
    logger.info(f"Заказ {order_id} обработан")
