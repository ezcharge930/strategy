from storage.api_client import OKXMarket
from storage.db_save import marketsave
from storage.config import MartketConfig
import asyncio


async def main():
    count = 0
    while count < MartketConfig.MAX_COLLECTIONS:
        ticker : dict = await OKXMarket.get_market_ticker()
        await marketsave.sava_market_data(ticker)
        await asyncio.sleep(1)
        count += 1
            

# 执行
if __name__ == '__main__':
    asyncio.run(main())
    


