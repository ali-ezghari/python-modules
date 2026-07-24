from ex0 import *

if __name__ == "__main__":
    fire = FlameFactory()
    base = fire.create_base()
    evolve = fire.create_evolve()
    print(evolve.describe())
    
