class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            print("Database connection object created")
        return cls._instance

    def connect(self):
        return "Database connection successful"


if __name__ == "__main__":
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    db3 = DatabaseConnection()
    print(db1.connect())
    print(db1 is db2, db2 is db3)