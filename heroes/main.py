



class Heroe:
    
    @staticmethod
    def validate_level(level: int) -> int:
        if level < 0:
            raise ValueError("level cant be lower than 0")
        elif level > 100:
            raise ValueError("level cant be greater than 100")
        return level

    
    unique_id = 0
    def __init__(self, name: str, level: int, habilities: list) -> None:
        self.id = Heroe.unique_id 
        self.name: str = name
        self._level: int = Heroe.validate_level(level)
        self.habilities = habilities
        Heroe.unique_id += 1

    @property
    def level(self):
        return self._level

    @level.setter
    def level(self, level):
        self._level = Heroe.validate_level(level)
    
    def level_up(self, level: int):
        new_level: int = self.level + level
        self._level = Heroe.validate_level(new_level)

    def downgrade(self, level: int):
        new_level: int = self.level - level
        self._level = Heroe.validate_level(new_level)

    def __str__(self):
        return f"Heroe(name={self.name}, level={self.level}, id={self.id}, habilities={self.habilities})"

    def __repr__(self) -> str:
        return f"Heroe(name={self.name}, level={self.level}, id={self.id}, habilities={self.habilities})"



if __name__ == '__main__':

    h1 = Heroe("pampara", 100, ["caca"])

    print(h1)
