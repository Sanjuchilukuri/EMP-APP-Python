from typing import TypeVar, Type, Dict

T = TypeVar("T") 
class Factory:
    __instances: Dict[Type, object] = {}

    @staticmethod
    def get_instance(service_class: Type[T]) -> T:
        if service_class not in Factory.__instances:
            Factory.__instances[service_class] = service_class()
        return Factory.__instances[service_class]
