from redis import Redis

redis_conn = Redis(host="localhost", port=6379, db=0)

## PART 1 - Basics commands

# insert
redis_conn.set("key_1", "some_value")

# update (by key)
redis_conn.set("key_1", "some_value_updated")

# get (by key) -> returns value in "byte" type
my_value = redis_conn.get("key_1")
print(my_value)

my_str_value = redis_conn.get("key_1").decode("utf-8")
print(my_str_value)

# delete (by key)
redis_conn.delete("key_1")

## PART 2 - Commands for Hash

# insert a hash
redis_conn.hset("my_hash", "name", "john") # it's similar to -> `my_hash = { "name" : "John" }`
# Add a new key-value to hash
redis_conn.hset("my_hash", "age", "30") # add "age" to my_hash
redis_conn.hset("my_hash", "city", "San Andreas")

# update a hash (by key)
redis_conn.hset("my_hash", "city", "Vice City")

# get a hash (by name and key) -> returns value in "byte" type
my_hash_val = redis_conn.hget("my_hash", "age")
my_hash_val2 = redis_conn.hget("my_hash", "age").decode("utf-8")

# delete a hash key
redis_conn.hdel("my_hash", "age")

# search for content existence -> returns 1 or 0
elem = redis_conn.exists("key_1")
print(elem)

# search on hash for content existence -> returns 1 or 0
hash_elem = redis_conn.hexists("my_hash","name")

## PART 3 - TTL (Time To Live) commands

# insert + TTL
redis_conn.set("key_1", "some_value", ex=10) # key_1'll expire in 10 seconds

# check TTL
ttl = redis_conn.ttl("key_1")
print(ttl) # returns 10

# update TTL
redis_conn.expire("key_1", 20) # key_1'll expire in 20 seconds
