def test_home_page_displays_title(tmp_path):
    from app import create_app

    app = create_app(tmp_path / "tasks.json")
    app.config["TESTING"] = True

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 201
    assert b"My Task Manager" in response.data


def test_user_can_add_task(tmp_path):
    from app import create_app

    app = create_app(tmp_path / "tasks.json")
    app.config["TESTING"] = True

    client = app.test_client()
    response = client.post(
        "/add",
        data={"task": "Complete my DevOps assignment"}
    )

    assert response.status_code == 302

    response = client.get("/")
    assert b"Complete my DevOps assignment" in response.data


def test_user_can_complete_task(tmp_path):
    from app import create_app

    app = create_app(tmp_path / "tasks.json")
    app.config["TESTING"] = True

    client = app.test_client()

    client.post("/add", data={"task": "Test my application"})

    response = client.post("/complete/1")
    assert response.status_code == 302

    response = client.get("/")
    assert b"(Completed)" in response.data


def test_empty_task_is_not_added(tmp_path):
    from app import create_app

    app = create_app(tmp_path / "tasks.json")
    app.config["TESTING"] = True

    client = app.test_client()
    client.post("/add", data={"task": "   "})

    response = client.get("/")
    assert b"No tasks yet" in response.data