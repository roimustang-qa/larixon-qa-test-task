import unittest
from vehicle import Car, Track

# Unit tests added

class TestCar(unittest.TestCase):
    def test_car_drive(self):
        car = Car(7)
        car.fill_up(50)
        car.drive(100)
        self.assertEqual(car.remaining_fuel(), 43)

    def test_car_not_enough_fuel(self):
        car = Car(7)
        car.fill_up(5)
        with self.assertRaises(ValueError):
            car.drive(100)


class TestTrack(unittest.TestCase):
    def test_track_drive(self):
        track = Track(15, 2)
        track.fill_up(200)
        track.drive(100)
        self.assertEqual(track.remaining_fuel(), 170)

    def test_track_not_enough_fuel(self):
        track = Track(15, 2)
        track.fill_up(10)
        with self.assertRaises(ValueError):
            track.drive(100)


if __name__ == "__main__":
    unittest.main()