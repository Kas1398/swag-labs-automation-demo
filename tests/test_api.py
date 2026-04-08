def test_public_api_get_users(page):
    """Stable GET request using a public demo endpoint"""
    response = page.request.get("https://jsonplaceholder.typicode.com/users")
    
    assert response.status == 200, f"Expected 200 but got {response.status}"
    data = response.json()
    assert len(data) >= 10
    print(f"✅ API test passed - Retrieved {len(data)} users")


def test_public_api_create_post(page):
    """Stable POST request"""
    response = page.request.post(
        "https://jsonplaceholder.typicode.com/posts",
        data={
            "title": "Automation Testing Demo",
            "body": "Playwright + Python project",
            "userId": 1
        }
    )
    
    assert response.status == 201
    json_data = response.json()
    assert "id" in json_data
    print("✅ API Create Post test passed (Status 201 Created)")