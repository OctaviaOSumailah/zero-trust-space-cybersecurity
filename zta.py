
def authenticate(entity):
    trusted_entities = ["ground_station", "satellite"]
    return entity in trusted_entities
