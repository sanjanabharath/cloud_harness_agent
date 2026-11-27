from cloud import get_db, Database

if __name__ == "__main__":
    try:
        db = get_db()
    finally:
        Database().close()