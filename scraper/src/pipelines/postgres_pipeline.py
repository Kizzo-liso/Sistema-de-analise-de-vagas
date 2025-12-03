from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError
from models.job import Job
from db.session import get_db_session

class PostgresPipeline:
    def __init__(self, db_url):
        self.engine = create_engine(db_url)
        self.Session = sessionmaker(bind=self.engine)

    def process_item(self, item):
        session = self.Session()
        job = Job(**item)

        try:
            session.add(job)
            session.commit()
        except IntegrityError:
            session.rollback()
        finally:
            session.close()

    def close_spider(self, spider):
        self.engine.dispose()