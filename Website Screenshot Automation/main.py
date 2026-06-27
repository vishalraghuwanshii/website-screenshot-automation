import asyncio
import pandas as pd

from screenshot import take_screenshot
from uploader import R2Uploader


INPUT_CSV = "input.csv"
OUTPUT_CSV = "output.csv"

URL_COLUMN = "Company Domain"
IMAGE_COLUMN = "Website Image"


async def main():

    uploader = R2Uploader()

    df = pd.read_csv(INPUT_CSV)

    if IMAGE_COLUMN not in df.columns:
        df[IMAGE_COLUMN] = ""

    for index, row in df.iterrows():

        url = str(row[URL_COLUMN]).strip()

        print("=" * 60)
        print(f"Processing {url}")

        screenshot = await take_screenshot(url)

        if screenshot is None:
            continue

        try:

            image_url = uploader.upload(screenshot)

            print("Uploaded!")

            print(image_url)

            df.loc[index, IMAGE_COLUMN] = image_url

        except Exception as e:

            print(e)

    df.to_csv(
        OUTPUT_CSV,
        index=False
    )

    print("\nDone!")


if __name__ == "__main__":
    asyncio.run(main())