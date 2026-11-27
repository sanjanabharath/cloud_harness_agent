
import boto3
import os

from dotenv import load_dotenv

load_dotenv()

region = os.getenv("AWS_REGION")

rds = boto3.client(
    "rds",
    region_name=region
)

response = rds.create_db_instance(
    DBInstanceIdentifier=os.getenv("DB_INSTANCE_ID"),

    Engine="postgres",

    DBInstanceClass="db.t3.micro",

    AllocatedStorage=20,

    StorageType="gp3",

    MasterUsername=os.getenv("DB_USERNAME"),

    MasterUserPassword=os.getenv("DB_PASSWORD"),

    DBName="mydatabase",

    Port=5432,

    VpcSecurityGroupIds=[
        os.getenv("DB_SECURITY_GROUP_ID")
    ],

    PubliclyAccessible=True,

    StorageEncrypted=True,

    BackupRetentionPeriod=1
)

print("Database creation requested!")
print(response["DBInstance"]["DBInstanceIdentifier"])

# Wait until the database is ready
waiter = rds.get_waiter("db_instance_available")

print("Waiting for database to become available...")

waiter.wait(
    DBInstanceIdentifier=os.getenv("DB_INSTANCE_ID")
)

print("Database is now available!")

response = rds.describe_db_instances(
    DBInstanceIdentifier=os.getenv("DB_INSTANCE_ID")
)

db_instance = response["DBInstances"][0]

endpoint = db_instance["Endpoint"]["Address"]
port = db_instance["Endpoint"]["Port"]

print("Database endpoint:", endpoint)
print("Database port:", port)

