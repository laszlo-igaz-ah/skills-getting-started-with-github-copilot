import pytest


class TestUnregister:
    """Tests for DELETE /activities/{activity_name}/participants endpoint."""

    def test_unregister_success_returns_200(self, client):
        """Test successful participant removal returns 200 status."""
        # Arrange
        activity_name = "Chess Club"
        email_to_remove = "michael@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email_to_remove}
        )
        
        # Assert
        assert response.status_code == 200

    def test_unregister_success_removes_participant(self, client):
        """Test that unregister successfully removes participant from list."""
        # Arrange
        activity_name = "Chess Club"
        email_to_remove = "michael@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email_to_remove}
        )
        activities_response = client.get("/activities")
        activities = activities_response.json()
        
        # Assert
        assert response.status_code == 200
        assert email_to_remove not in activities[activity_name]["participants"]

    def test_unregister_success_returns_confirmation_message(self, client):
        """Test that unregister returns a confirmation message."""
        # Arrange
        activity_name = "Chess Club"
        email_to_remove = "michael@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email_to_remove}
        )
        result = response.json()
        
        # Assert
        assert "message" in result
        assert email_to_remove in result["message"]
        assert activity_name in result["message"]

    def test_unregister_nonexistent_participant_returns_404(self, client):
        """Test that removing non-existent participant returns 404."""
        # Arrange
        activity_name = "Chess Club"
        email_not_signed_up = "nobody@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email_not_signed_up}
        )
        
        # Assert
        assert response.status_code == 404

    def test_unregister_nonexistent_participant_returns_error_message(self, client):
        """Test that removing non-existent participant returns error message."""
        # Arrange
        activity_name = "Chess Club"
        email_not_signed_up = "nobody@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email_not_signed_up}
        )
        result = response.json()
        
        # Assert
        assert response.status_code == 404
        assert "detail" in result
        assert "not found" in result["detail"].lower()

    def test_unregister_missing_activity_returns_404(self, client):
        """Test that unregister for non-existent activity returns 404."""
        # Arrange
        activity_name = "Nonexistent Activity"
        email = "student@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 404

    def test_unregister_missing_activity_returns_error_message(self, client):
        """Test that unregister for non-existent activity returns error message."""
        # Arrange
        activity_name = "Nonexistent Activity"
        email = "student@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email}
        )
        result = response.json()
        
        # Assert
        assert response.status_code == 404
        assert "detail" in result
        assert "not found" in result["detail"].lower()

    def test_unregister_preserves_other_participants(self, client):
        """Test that removing one participant keeps others unchanged."""
        # Arrange
        activity_name = "Chess Club"
        email_to_remove = "michael@mergington.edu"
        other_participant = "daniel@mergington.edu"
        
        # Act
        client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email_to_remove}
        )
        activities_response = client.get("/activities")
        activities = activities_response.json()
        
        # Assert
        assert other_participant in activities[activity_name]["participants"]

    def test_unregister_does_not_affect_other_activities(self, client):
        """Test that removing participant from one activity doesn't affect others."""
        # Arrange
        remove_from_activity = "Chess Club"
        other_activity = "Programming Class"
        original_response = client.get("/activities")
        original_activities = original_response.json()
        original_other_participants = original_activities[other_activity]["participants"].copy()
        
        email_to_remove = "michael@mergington.edu"
        
        # Act
        client.delete(
            f"/activities/{remove_from_activity}/participants",
            params={"email": email_to_remove}
        )
        updated_response = client.get("/activities")
        updated_activities = updated_response.json()
        
        # Assert
        assert updated_activities[other_activity]["participants"] == original_other_participants
