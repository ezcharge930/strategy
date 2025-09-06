import aiosqlite


def init_database():
    
    conn = aiosqlite.connect('trading_data.db')
    cursor = conn.cursor()
    
    # 创建K线数据表
    ## 秒级别的数据
    cursor.execute(
        '''
        create table if not exists swap_market_data (
            id integer primary key autoincrement,   -- 自增主键
            instType TEXT not null,                 -- 产品类型(SWAP)
            instId TEXT not null,                   -- 产品ID(如 BTC-USD-SWAP)
            last REAL not null,                     -- 最新成交价
            lastSz REAL not null,                   -- 最新成交量
            askPx REAL not null,                    -- 卖一价
            askSz REAL not null,                    -- 卖一量
            bidPx REAL not null,                    -- 买一价
            bidSz REAL not null,                    -- 买一量
            open24h REAL not null,                  -- 24h开盘价
            high24h REAL not null,                  -- 24h最高价
            low24h REAL not null,                   -- 24h最低价
            volCcy24h REAL not null,                -- 24h成交量(以计价货币为单位)
            vol24h REAL not null,                   -- 24h小时成交量(以张为单位)
            ts INTEGER not null,                    -- 时间戳(毫秒)
            sodUtc0 REAL,                           -- UTC 0 时开盘价
            sodUtc8 REAL,                           -- UTC 8 时开盘价
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 数据创建时间
            UNIQUE(instId, ts)                     -- 唯一约束,防止重复数据
        )
        ''')
    ## 1min分钟级别的数据
    conn.commit()
    cursor.close()
    conn.close()