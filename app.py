import logging

## basic logging settings


logging.basicConfig(
    
    level = logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler('app1.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("ArithmeticApp")

def add(a,b):
    result = a+b
    logger.debug(f"Adding {a} & {b} = {result}")
    return result

def subtract(a,b):
    result = a-b
    logger.debug(f"Subtracting {a} - {b} = {result}")
    return result

def multiply(a,b):
    result = a*b
    logger.debug(f"Multiplying {a} * {b} = {result}")
    return result

def divide(a,b):
    try:
        result = a/b
        logger.debug(f"Dividing {a} / {b} = {result}")
    except ZeroDivisionError as ex:
        logger.error(f"Cannot divide {a} by zero!")
        return None
    
add(10,15)
subtract(15,10)
multiply(5,4)
divide(10,5)
divide(5,0)

for handler in logging.root.handlers:
    handler.flush()
    handler.close()