class FeatureStore:
    def __init__(self):
        self.data = {}
    def write(self, user_id, features):
        self.data[user_id] = features
    def read(self, user_id):
        return self.data.get(user_id, {})

store = FeatureStore()
store.write(1, {"age": 25, "clicks_7d": 12, "purchases": 3})
store.write(2, {"age": 40, "clicks_7d": 2, "purchases": 0})
print("user 1 features:", store.read(1))
print("user 2 features:", store.read(2))
