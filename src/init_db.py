import random
import struct
import zlib
from datetime import date, timedelta

from database import Base, engine, SessionLocal
import models


def make_png(width, height):
    """Creates a grayscale PNG of a simple room: white = free, black = wall."""
    wall = max(4, width // 80)
    box_x = range(width * 2 // 5, width * 3 // 5)
    box_y = range(height * 2 // 5, height * 3 // 5)

    rows = bytearray()
    for y in range(height):
        rows.append(0)  # PNG filter type of this row
        for x in range(width):
            is_border = x < wall or y < wall or x >= width - wall or y >= height - wall
            is_box = x in box_x and y in box_y
            rows.append(0 if is_border or is_box else 254)

    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data)))

    header = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(bytes(rows))) + chunk(b"IEND", b""))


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
                    karte=make_png(width, height),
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