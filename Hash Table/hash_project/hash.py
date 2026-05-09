class HashTable:
    def __init__(self):
        self.collection = {}
    
    def hash(self, key):
        hashed_value = 0
        for char in key:
            hashed_value += ord(char)
        return hashed_value
    
    def add(self, key, value):
        hashed_key = self.hash(key)

        if hashed_key not in self.collection:
            self.collection[hashed_key] = {}

        self.collection[hashed_key][key] = value

    def remove(self, key):
        hashed_key = self.hash(key)
        bucket = self.collection.get(hashed_key)

        if bucket and key in bucket:
            del bucket[key]

            # clean up empty bucket
            if not bucket:
                del self.collection[hashed_key]

    def lookup(self, key):
        hashed_key = self.hash(key)
        bucket = self.collection.get(hashed_key)

        if bucket:
            return bucket.get(key)

        return None

        
            
table = HashTable()

print(table.hash('golf'))
table.add('golf', 'sport')
table.add('dear', 'friend')
table.add('read', 'book')

print(table.lookup('golf'))

table.remove('golf')
print(table.lookup('golf'))

print(table.lookup('cfc'))
table.add('rose', 'flower')
print(table)

