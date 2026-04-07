import logging

logging.basicConfig(
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

logging.debug('pipleines started')
logging.info('pipleines started')
logging.warning('pipleines started')
logging.error('pipleines started')
logging.critical('pipleines started')

try:
    amount = '10'
    total = int(amount) + 20
    logging.info(f'total amount calculated: {total}')
except Exception as e:
    logging.error(f'pipeline failed: {e}')

logging.info('pipeline finished')