from loguru import logger

# create log file
logger.add("trades.log", rotation="1 MB")

def get_logger():
    return logger