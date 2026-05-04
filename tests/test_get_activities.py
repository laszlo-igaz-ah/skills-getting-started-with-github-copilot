import pytest


class TestGetActivities:
    """Tests for GET /activities endpoint."""

    def test_get_activities_returns_200(self, client):
        """Test that GET /activities returns a 200 status code."""
        # Arrange
        expected_status = 200
        
        # Act
        response = client.get("/activities")
        
        # Assert
        assert response.status_code == expected_status

    def test_get_activities_returns_dict(self, client):
        """Test that GET /activities returns a dictionary."""
        # Arrange
        expected_type = dict
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert isinstance(activities, expected_type)

    def test_get_activities_contains_expected_activity_names(self, client):
        """Test that response includes expected activity entries."""
        # Arrange
        expected_activities = ["Chess Club", "Programming Class", "Gym Class"]
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for activity_name in expected_activities:
            assert activity_name in activities

    def test_get_activities_has_required_fields(self, client):
        """Test that each activity has required fields."""
        # Arrange
        required_fields = ["description", "schedule", "max_participants", "participants"]
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for activity_name, activity_details in activities.items():
            for field in required_fields:
                assert field in activity_details, f"Field '{field}' missing in {activity_name}"

    def test_get_activities_participants_is_list(self, client):
        """Test that participants field is a list."""
        # Arrange
        expected_type = list
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for activity_name, activity_details in activities.items():
            assert isinstance(activity_details["participants"], expected_type)

    def test_get_activities_shows_correct_participant_count(self, client):
        """Test that participant lists have expected counts."""
        # Arrange
        expected_counts = {
            "Chess Club": 2,
            "Programming Class": 2,
            "Gym Class": 2
        }
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for activity_name, expected_count in expected_counts.items():
            assert len(activities[activity_name]["participants"]) == expected_count
