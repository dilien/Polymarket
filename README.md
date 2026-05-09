Polymarket trading bot


1) Best to run in EU-EAST-1 or dublin on aws. This is the most minimal ping region.



The goal of the robot is to:

Find the peaks and dips in the yes/no graph
At the predicted peaks/dips sell and buy the approriate tokens
Market resolved can be thought of as the final dip/peak in this graph, where tokens are auto sold

Information avaliable:

All of the API -> not exactly sure what it means and how to translate into useful data
Bitcoin prices -> 1 second resolution so not great. 



both crypto.py and main.py gather data. The size of price data is really huge so it is compressed. Soon we might run out of storage space..


it looks like polymarket has a tax of 0.07 or 7% for the crypto market. Yikes. However, this is partially reduced if I place buy/sell orders as i make a liquidity reward thing(?)