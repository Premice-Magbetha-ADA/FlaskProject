import pytest

from app import app, db, User


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.app_context():
        db.create_all()

    with app.test_client() as client:
        yield client

    with app.app_context():
        db.drop_all()


def register(client, username="testuser", password="password123"):
    return client.post(
        "/register",
        data={"username": username, "password": password},
        follow_redirects=True,
    )


def login(client, username="testuser", password="password123"):
    return client.post(
        "/login",
        data={"username": username, "password": password},
        follow_redirects=True,
    )


def test_homepage_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Blog Posts" in response.data


def test_user_can_register(client):
    response = register(client)

    assert response.status_code == 200
    assert b"Registration successful" in response.data

    with app.app_context():
        user = User.query.filter_by(username="testuser").first()
        assert user is not None


def test_duplicate_username_is_rejected(client):
    register(client)
    response = register(client)

    assert b"Username is already taken" in response.data


def test_short_username_is_rejected(client):
    response = register(client, username="ab", password="password123")

    assert b"Username must be between 3 and 30 characters" in response.data


def test_short_password_is_rejected(client):
    response = register(client, username="testuser", password="short")

    assert b"Password must be at least 8 characters long" in response.data


def test_password_is_hashed(client):
    register(client, username="secureuser", password="password123")

    with app.app_context():
        user = User.query.filter_by(username="secureuser").first()

        assert user is not None
        assert user.password_hash != "password123"
        assert "password123" not in user.password_hash


def test_user_can_login(client):
    register(client)
    response = login(client)

    assert b"Login successful" in response.data
    assert b"Logged in as testuser" in response.data


def test_wrong_password_is_rejected(client):
    register(client)
    response = login(client, password="wrongpassword")

    assert b"Invalid username or password" in response.data
    assert b"Logged in as testuser" not in response.data


def test_user_can_logout(client):
    register(client)
    login(client)

    response = client.get("/logout", follow_redirects=True)

    assert b"You have been logged out" in response.data
    assert b"Login" in response.data
    