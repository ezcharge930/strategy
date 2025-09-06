import okx.MarketData as MarketData
from storage.config import MartketConfig
from storage.type import CoinMartketPrice

class Market:
    def __init__(self, marketconfig = MartketConfig.config):
        # print(marketconfig)
        config_dict = marketconfig.get('api')
        self.MarketDataAPI = MarketData.MarketAPI(**config_dict)
        self.instId = marketconfig.get('symbol')
        # print(self.instId)
        
    async def get_market_ticker(self) -> CoinMartketPrice :
        try:
            # MarketDataAPI = MarketData.MarketAPI(flag=API_FLAG)
            # response : dict = MarketDataAPI.get_ticker(instId = SYMBOL)
            # print(response)
            response = self.MarketDataAPI.get_ticker(self.instId)
            if response['code'] == '0':
                ticker : dict = response['data'][0]
                # print(ticker)
                return CoinMartketPrice(**ticker)
            
            else:
                return None
        except Exception as e:
            print(f'数据获取异常:{e}')
        return None
        
    
OKXMarket = Market()
        
        





    