from src.strategies.institutional_v5 import InstitutionalStrategyV5
from src.strategies.war_room import WarRoomGoldStrategy
from src.strategies.btc_sell_liquidity import BTCSellLiquidityStrategy
from src.strategies.smc_strategy_v6 import SMCStrategyV6

STRATEGY_MAP = {
    "v5": InstitutionalStrategyV5,
    "institutional_v5": InstitutionalStrategyV5,
    "war_room": WarRoomGoldStrategy,
    "btc_sell_liquidity": BTCSellLiquidityStrategy,
    "smc_v6": SMCStrategyV6
}

def get_strategy(strategy_name, symbol, config):
    """
    Factory function to return a strategy instance based on name.
    """
    strategy_class = STRATEGY_MAP.get(strategy_name.lower(), InstitutionalStrategyV5)
    return strategy_class(symbol, config)
