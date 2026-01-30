import logging

def setup_logger(name="rag"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Prevent adding multiple handlers if the function is called multiple times
    if not logger.hasHandlers():
        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(logging.DEBUG)

        # Formatter - CORRECTED: changed 'messages' to 'message'
        formatter = logging.Formatter("[%(asctime)s] [%(levelname)s] - %(message)s")
        ch.setFormatter(formatter)

        logger.addHandler(ch)

    return logger

# Usage
logger = setup_logger()
logger.info("Logger is now configured correctly.")


logger = setup_logger()