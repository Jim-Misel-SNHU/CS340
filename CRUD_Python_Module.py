# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password):
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = username 
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient(
            HOST,
            PORT,
            username=USER,
            password=PASS,
            authSource="admin"
        )
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
    def get_next_record_number(self):
        """Return the next rec_num, starting at 1 for an empty collection.

        Convert rec_num values to numbers because CSV imports may store them
        as strings. Ignore records with missing or invalid rec_num values.
        """
        pipeline = [
            {
                "$group": {
                    "_id": None,
                    "highest_rec_num": {
                        "$max": {
                            "$convert": {
                                "input": "$rec_num",
                                "to": "long",
                                "onError": 0,
                                "onNull": 0,
                            }
                        }
                    },
                }
            }
        ]
        results = list(self.collection.aggregate(pipeline))
        highest = results[0]["highest_rec_num"] if results else 0
        return int(highest or 0) + 1   
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        """Insert one document. Return True if successful, otherwise False."""
        if not isinstance(data, dict) or not data:
            return False

        try:
            # Make a copy so insert_one() does not change the input dictionary.
            document = data.copy()
            if "rec_num" not in document:
                document["rec_num"] = self.get_next_record_number()

            result = self.collection.insert_one(document)
            return bool(result.acknowledged and result.inserted_id is not None)
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Create failed: {error}")
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        """Find matching documents and return them as a list, or [] on error.

        An empty dictionary {} can be used to find all documents.
        """
        if not isinstance(query, dict):
            return []

        try:
            # find() returns a cursor; list() retrieves all matching documents.
            cursor = self.collection.find(query)
            return list(cursor)
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Read failed: {error}")
            return []
        
    # Create method to implement the U in CRUD.
    def update(self, query, data):
        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(data, dict) or not data:
            return 0

        try:
            result = self.collection.update_many(
                query, {"$set": data}
            )
            return result.modified_count

        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Update failed: {error}")
            return 0

    # Create method to implement the D in CRUD.
    def delete(self, query):
        if not isinstance(query, dict) or not query:
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count

        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Delete failed: {error}")
            return 0