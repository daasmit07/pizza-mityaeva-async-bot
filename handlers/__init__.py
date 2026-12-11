from handlers.ensure_user import EnsureUserHandler
from handlers.update_logger import UpdateLoggerHandler
from handlers.start import StartHandler
from handlers.pizza_type import PizzaTypeHandler
from handlers.pizza_size import PizzaSizeHandler
from handlers.pizza_drink import PizzaDrinkHandler
from handlers.unknown import UnknownHandler

def get_handlers():
    return [
        UpdateLoggerHandler(),
        EnsureUserHandler(),
        StartHandler(),
        PizzaTypeHandler(),
        PizzaSizeHandler(),
        PizzaDrinkHandler(),
        UnknownHandler()
    ]