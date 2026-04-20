from enum import Enum
from Coordinate import Coordinate

class Destination(Enum):
    CHARGING = Coordinate(600, 50)
    TABLE1 = Coordinate(490, 450)
    TABLE2 = Coordinate(670, 450)

    @property
    def coord(self) -> Coordinate:
        return self.value

    def to_tuple(self):
        return self.coord.to_tuple()
