import unittest
from unittest.mock import patch, MagicMock
import weather

class TestWeatherApp(unittest.TestCase):

    @patch("weather.requests.get")
    def test_get_coordinates_success(self, mock_get):
        # Arrange
        mock_response = MagicMock()
        mock_response.json.return_value = [{"lat": "42.5745", "lon": "-71.9912"}]
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        # Act
        lat, lon = weather.get_coordinates("Gardner, MA")

        # Assert
        self.assertEqual(lat, "42.5745")
        self.assertEqual(lon, "-71.9912")
        mock_get.assert_called_once()

    @patch("weather.requests.get")
    def test_get_noaa_endpoint_success(self, mock_get):
        # Arrange
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "properties": {
                "forecast": "https://weather.gov"
            }
        }
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        # Act
        url = weather.get_noaa_endpoint("42.5745", "-71.9912")

        # Assert
        self.assertEqual(url, "https://weather.gov")

    @patch("weather.requests.get")
    def test_get_noaa_forecast_success(self, mock_get):
        # Arrange
        stub_data = {"properties": {"periods": [{"number": 1, "temperature": 48}]}}
        mock_response = MagicMock()
        mock_response.json.return_value = stub_data
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        # Act
        result = weather.get_noaa_forecast("https://weather.gov")

        # Assert
        self.assertEqual(result["properties"]["periods"][0]["temperature"], 48)

if __name__ == "__main__":
    unittest.main()