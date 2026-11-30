from neo4j import GraphDatabase
from backend.services.config import (
    NEO4J_URI,
    NEO4J_USERNAME,
    NEO4J_PASSWORD,
    NEO4J_DATABASE
)

driver = GraphDatabase.driver(
    NEO4J_URI,
    auth=(NEO4J_USERNAME, NEO4J_PASSWORD)
)

def get_session():
    return driver.session(database=NEO4J_DATABASE)



# # knowledge_graph/neo4j/connection.py
# from neo4j import GraphDatabase

# # Neo4j connection details
# URI = "  "   # your instance is blinkit, but connection URI stays the same
# USER = "   "
# PASSWORD = "Neo4j password"      # put your Neo4j password here
# DATABASE = "    "              # use the default database

# # Create driver
# driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))

# # Function to get a session for the default database
# def get_session():
#     return driver.session(database=DATABASE)
