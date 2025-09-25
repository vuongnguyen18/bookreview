import pytest, os, shutil
from app import database
@pytest.fixture(scope='session', autouse=True)
def prepare_db(tmp_path_factory):
    # Ensure a clean sqlite db for tests if using sqlite
    data_dir = os.path.join(os.getcwd(), 'data')
    if os.path.exists(data_dir):
        shutil.rmtree(data_dir)
    os.makedirs(data_dir, exist_ok=True)
    database.init_db()
    yield
