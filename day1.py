dict = {  
    "key": "value",  
    "name": "apnacollege",
    "subjects": ["python", "c", "java"],
    "topics" : ("dict", "set"),
    "learning": "coding",
    "age":35,
    "is_adult": True,
    "marks": 94.4,
}
print(dict)

#Creating Dict
stock_prices = {
    'company' : 'KPMG',
    'price' : 1230
}
print(type(stock_prices))
print(stock_prices)

#Dict Operations
#Add Key & Value
stock_prices['EDIDTA'] = 14548
stock_prices['Put Option'] = 'Buy'

#Update ELement 
stock_prices['company'] = 'Celebal'
print(stock_prices)

#Length of Dict
print(len(stock_prices))

#print the value of a key
print(stock_prices["EDIDTA"])


#1st Method 
print(stock_prices.items())

#2nd Method 
print(stock_prices.values())

#3rd Method 
print(stock_prices.keys())

list = list(stock_prices.values())
print(list)

stock_prices.clear()
print(stock_prices)

text = "A futures contract is a derivative but the futures exchange doesn't call them derivatives they call them futures"

word_count = {}

texts = text.split()

for word in texts:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)

#SET 
companies = {'GOOGLE', 'CELEBAL','AMAZONE', 'CELEBAL'}
print(companies)

#list to set
list = [12,40,25,42,98,25]
set = set(list)
print(set)

#operation and type
set.clear()
print(set.clear())
print(type(set))

#len,max,min
print(len(companies))
print(max(companies))
print(min(companies))

#add a element
prices = {10,5,78,45,96}
prices.add(50)
print(prices)

#remove and discard
# prices = {10,25,42,45,75}
# print(prices.remove(29)) # throw an error 

prices = {52,45,75,84,95}
prices.discard(40)   # does not throw an error if element does not exist 
print(prices)

#pop
prices = {10,25,42,45,75}
prices.pop
print(prices)

#delete a set
del prices

#UNION 
old_price = {10,25,40,78,90}
new_price = {10,50,25,85,70}

print(old_price.union(new_price))