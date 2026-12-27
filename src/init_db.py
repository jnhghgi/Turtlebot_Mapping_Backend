import random
from datetime import date, timedelta

from database import Base, engine, SessionLocal
import models


def make_grid(width, height):
    """Creates an occupancy grid of a simple room, one int8 per cell, row by row."""
    wall = max(4, width // 80)
    box_x = range(width * 2 // 5, width * 3 // 5)
    box_y = range(height * 2 // 5, height * 3 // 5)

    cells = bytearray()
    for y in range(height):
        for x in range(width):
            outside = x < wall or y < wall or x >= width - wall or y >= height - wall
            is_wall = (x < 2 * wall or y < 2 * wall
                       or x >= width - 2 * wall or y >= height - 2 * wall)
            if outside:
                cells.append(255)  # -1 as int8: unknown
            elif is_wall or (x in box_x and y in box_y):
                cells.append(100)  # occupied
            else:
                cells.append(0)    # free
    return bytes(cells)


def create_tables():
    Base.metadata.create_all(bind=engine)


def seed_data():
    db = SessionLocal()
    try:
        # Don't seed twice
        if db.query(models.Robot).first():
            print("Database already contains data, skipping seed.")
            return

        # --- Robots (name max 16 chars, modell max 32 chars) ---
        robots = [
            models.Robot(name="Rosie", modell="Roborock S7 MaxV"),
            models.Robot(name="Wall-E", modell="iRobot Roomba j7+"),
            models.Robot(name="Turtlebot-01", modell="TurtleBot3 Burger"),
            models.Robot(name="Atlas", modell="Clearpath Husky A200"),
        ]
        db.add_all(robots)
        db.commit()  # commit so the IDs are generated

        # --- Mapsessions (status max 64 chars) ---
        statuses = ["completed", "running", "failed", "aborted", "paused"]
        today = date.today()
        mapsessions = []
        for i, robot in enumerate(robots):
            for j in range(3):  # 3 sessions per robot
                start = today - timedelta(days=random.randint(10, 60))
                end = start + timedelta(days=random.randint(0, 3))
                mapsessions.append(
                    models.Mapsession(
                        robot_id=robot.id,
                        startzeit=start,
                        endzeit=end,
                        status=statuses[(i + j) % len(statuses)],
                    )
                )
        db.add_all(mapsessions)
        db.commit()

        # --- Maps (name max 16, methode max 32, ursprung max 128) ---
        methods = ["SLAM", "Gmapping", "Cartographer", "Hector SLAM"]
        maps = []
        for idx, session in enumerate(mapsessions):
            width = random.choice([200, 400, 800, 1024])
            height = random.choice([200, 400, 600, 768])
            origin_x = round(random.uniform(-10, 10), 2)
            origin_y = round(random.uniform(-10, 10), 2)

            maps.append(
                models.Map(
                    mapsession_id=session.id,
                    name=f"Map_{idx + 1:03d}",
                    methode=methods[idx % len(methods)],
                    width=width,
                    height=height,
                    ursprung=f"x={origin_x}, y={origin_y}, theta=0.0",
                    karte=make_grid(width, height),
                    resolution=random.choice([0.025, 0.05, 0.1]),
                )
            )
        db.add_all(maps)
        db.commit()

        print(
            f"Seeded {len(robots)} robots, "
            f"{len(mapsessions)} mapsessions and {len(maps)} maps."
        )
    except Exception as e:
        db.rollback()
        print(f"Error while seeding: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    create_tables()
    seed_data()