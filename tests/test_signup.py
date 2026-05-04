import pytest


class TestSignup:
    """Tests for POST /activities/{activity_name}/signup endpoint."""

    def test_signup_success_returns_200(self, client):
        """Test successful signup returns 200 status."""
        # Arrange
        activity_name = "Chess Club"
        email = "newstudent@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 200

    def test_signup_success_adds_participant(self, client):
        """Test that signup successfully adds participant to participants list."""
        # Arrange
        activity_name = "Chess Club"
        email = "newstudent@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        activities_response = client.get("/activities")
        activities = activities_response.json()
        
        # Assert
        assert response.status_code == 200
        assert email in activities[activity_name]["participants"]

    def test_signup_success_returns_confirmation_message(self, client):
        """Test that signup returns a confirmation message."""
        # Arrange
        activity_name = "Chess Club"
        email = "newstudent@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        result = response.json()
        
        # Assert
        assert "message" in result
        assert email in result["message"]
        assert activity_name in result["message"]

    def test_signup_duplicate_returns_400(self, client):
        """Test that duplicate signup returns 400 Bad Request."""
        # Arrange
        activity_name = "Chess Club"
        already_signed_up_email = "michael@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": already_signed_up_email}
        )
        
        # Assert
        assert response.status_code == 400

    def test_signup_duplicate_returns_error_message(self, client):
        """Test that duplicate signup returns meaningful error message."""
        # Arrange
        activity_name = "Chess Club"
        already_signed_up_email = "michael@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": already_signed_up_email}
        )
        result = response.json()
        
        # Assert
        assert response.status_code == 400
        assert "detail" in result
        assert "already signed up" in result["detail"].lower()

    def test_signup_missing_activity_returns_404(self, client):
        """Test that signup for non-existent activity returns 404."""
        # Arrange
        activity_name = "Nonexistent Activity"
        email = "student@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 404

    def test_signup_missing_activity_returns_error_message(self, client):
        """Test that signup for non-existent activity returns error message."""
        # Arrange
        activity_name = "Nonexistent Activity"
        email = "student@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        result = response.json()
        
        # Assert
        assert response.status_code == 404
        assert "detail" in result
        assert "not found" in result["detail"].lower()

    def test_signup_does_not_modify_other_activities(self, client):
        """Test that signing up for one activity doesn't affect others."""
        # Arrange
        signup_activity = "Chess Club"
        other_activity = "Programming Class"
        original_activity_response = client.get(f"/activities")
        original_activities = original_activity_response.json()
        original_other_participants = original_activities[other_activity]["participants"].copy()
        
        email = "newstudent@mergington.edu"
        
        # Act
        client.post(
            f"/activities/{signup_activity}/signup",
            params={"email": email}
        )
        updated_response = client.get("/activities")
        updated_activities = updated_response.json()
        
        # Assert
        assert updated_activities[other_activity]["participants"] == original_other_participants
