import aiocsv
import aiofiles

from src.data.model.locomotive import Locomotive
from src.infra.database import async_session


async def insert_data() -> None:
    async with async_session() as session:
        try:
            async with aiofiles.open("locos.csv", encoding="utf-8") as f:
                reader = aiocsv.AsyncDictReader(f, delimiter=";")
                async for row in reader:
                    session.add(
                        Locomotive(
                            series=row["series"],
                            introduced_year=int(row["introduced"]),
                            retired_year=int(row["retired"]),
                            nickname=None
                            if row["nickname"] == "-"
                            else row["nickname"],
                            type="P" if row["type"] == "Пассажирский" else "F",
                            axle=row["axle"],
                            speed=int(row["speed"]),
                            power=int(row["power"]),
                            weight=int(row["weight"]),
                            factories=[
                                f.strip() for f in row["factories"].split(",")
                            ],
                        )
                    )
                await session.commit()

        except Exception as ex:
            print(ex)
            await session.rollback()
