"""
Difficulty Profile - Multi-dimensional difficulty scaling system
"""
from game.entities.debris import DebrisSize
from config import WaveConfig


class WaveProfile:
    """Profile for a single wave's difficulty parameters"""

    def __init__(self, wave_number):
        """
        Initialize wave profile

        Args:
            wave_number: int
        """
        self.wave_number = wave_number
        self.total_debris_count = self._calculate_total_debris()
        self.size_distribution = self._calculate_size_distribution()
        self.speed_multiplier = self._calculate_speed_multiplier()
        self.is_special_wave = self._check_special_wave()

    def _calculate_total_debris(self):
        """
        Calculate total number of debris for this wave

        Returns:
            int
        """
        # Base progression
        count = WaveConfig.STARTING_DEBRIS + (self.wave_number - 1) * WaveConfig.DEBRIS_PER_WAVE

        # Breather waves have fewer debris
        if self.wave_number in WaveConfig.BREATHER_WAVES:
            count = max(2, count - 4)

        # Cap at maximum
        return min(count, WaveConfig.MAX_DEBRIS_PER_WAVE)

    def _calculate_size_distribution(self):
        """
        Calculate debris size distribution (percentages)

        Returns:
            dict: {DebrisSize: float} where float is 0.0-1.0
        """
        # Early waves: More large debris (easier, more splits, more forgiving)
        # Late waves: More small debris (harder to hit, fewer splits, more challenging)

        if self.wave_number <= 3:
            # Early game: 60% large, 30% medium, 10% small
            return {
                DebrisSize.LARGE: 0.60,
                DebrisSize.MEDIUM: 0.30,
                DebrisSize.SMALL: 0.10
            }
        elif self.wave_number <= 7:
            # Early-mid game: 45% large, 40% medium, 15% small
            return {
                DebrisSize.LARGE: 0.45,
                DebrisSize.MEDIUM: 0.40,
                DebrisSize.SMALL: 0.15
            }
        elif self.wave_number <= 12:
            # Mid game: 30% large, 50% medium, 20% small
            return {
                DebrisSize.LARGE: 0.30,
                DebrisSize.MEDIUM: 0.50,
                DebrisSize.SMALL: 0.20
            }
        elif self.wave_number <= 18:
            # Late-mid game: 20% large, 45% medium, 35% small
            return {
                DebrisSize.LARGE: 0.20,
                DebrisSize.MEDIUM: 0.45,
                DebrisSize.SMALL: 0.35
            }
        else:
            # End game: 10% large, 30% medium, 60% small
            return {
                DebrisSize.LARGE: 0.10,
                DebrisSize.MEDIUM: 0.30,
                DebrisSize.SMALL: 0.60
            }

    def _calculate_speed_multiplier(self):
        """
        Calculate speed multiplier for this wave

        Returns:
            float
        """
        # Increase speed by 8% per wave, capped at 2.5x
        multiplier = 1.0 + (self.wave_number - 1) * WaveConfig.SPEED_INCREASE_PER_WAVE
        return min(multiplier, WaveConfig.MAX_SPEED_MULTIPLIER)

    def _check_special_wave(self):
        """
        Check if this is a special wave type

        Returns:
            bool
        """
        return (self.wave_number in WaveConfig.BELT_WAVES or
                self.wave_number in WaveConfig.CROSSFIRE_WAVES or
                self.wave_number in WaveConfig.BREATHER_WAVES)

    def get_debris_composition(self):
        """
        Get list of debris sizes to spawn for this wave

        Returns:
            List of DebrisSize
        """
        debris_list = []

        # Calculate counts for each size
        large_count = int(self.total_debris_count * self.size_distribution[DebrisSize.LARGE])
        medium_count = int(self.total_debris_count * self.size_distribution[DebrisSize.MEDIUM])
        small_count = self.total_debris_count - large_count - medium_count  # Remainder

        # Build list
        debris_list.extend([DebrisSize.LARGE] * large_count)
        debris_list.extend([DebrisSize.MEDIUM] * medium_count)
        debris_list.extend([DebrisSize.SMALL] * small_count)

        return debris_list


class DifficultyProfile:
    """Manages difficulty progression across waves"""

    def __init__(self):
        """Initialize difficulty profile system"""
        pass

    def get_wave_profile(self, wave_number):
        """
        Get difficulty profile for a specific wave

        Args:
            wave_number: int

        Returns:
            WaveProfile
        """
        return WaveProfile(wave_number)
