class Config:
    SECRET_KEY = 'weder123'
    DEBUG = False


class DevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = (
        'sqlite:///C:/Users/weder/projetos.dev/dedpou/dedpou_dev.db'
    )
    DEBUG = True


class TestingConfig(Config):
    SQLACLHEMY_DATABASE_URI = 'sqlite:///:memory:'
    TESTING = True
