import aiosqlite
# from storage.api_client import Market
from storage.config import MartketConfig
from storage.type import CoinMartketPrice

class MarketSave:
    def __init__(self, marketconfig = MartketConfig.config):
        self.db_path = marketconfig.get('database').get('path')
    
    # 存储K线数据
    async def sava_market_data(self, ticker_data: CoinMartketPrice):
        if ticker_data is None:
            print('传入的数据为空,跳过保存')
            return
        print(f"准备连接数据库: {self.db_path}")
        
        try:
            ticker : dict = ticker_data.to_dict()
            async with aiosqlite.connect(self.db_path) as conn:
                print("数据库连接成功")
                async with conn.cursor() as cursor:
                    # ticker = ticker_data.__dict__
                    # print(ticker)
                    insert_data : list = (
                        ticker.get('instType',''),
                        ticker.get('instId',''),
                        ticker.get('last',''),
                        ticker.get('lastSz',''),
                        ticker.get('askPx',''),
                        ticker.get('askSz',''),
                        ticker.get('bidPx',''),
                        ticker.get('bidSz',''),
                        ticker.get('open24h',''),
                        ticker.get('high24h',''),
                        ticker.get('low24h',''),
                        ticker.get('volCcy24h',''),
                        ticker.get('vol24h',''),
                        ticker.get('ts',''),
                        ticker.get('sodUtc0',''),
                        ticker.get('sodUtc8','')
                    )
                    # print(insert_data)
                    await cursor.execute(
                        '''
                        insert into swap_market_data (
                            instType,instId,last,lastSz,
                            askPx,askSz,bidPx,bidSz,open24h,
                            high24h,low24h,volCcy24h,vol24h,
                            ts,sodUtc0,sodUtc8
                        )
                        values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                        ''',insert_data)
                    await conn.commit()
                    print("事务已提交")
            
        except Exception as e:
            print(f'保存数据时发送错误:{e}')
            
marketsave = MarketSave()