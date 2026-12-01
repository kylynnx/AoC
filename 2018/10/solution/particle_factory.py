import re

from particle import Particle
from point import Point


class ParticleFactory:
    @staticmethod
    def deserialize_particle(particle_str: str) -> Particle:
        re_match = re.match(
            r"^position=<(\s?-?[0-9]+),(\s+?-?[0-9]+)> velocity=<(\s?-?[0-9]+),(\s+?-?[0-9]+)>$",
            particle_str
        )

        return Particle(
            position=Point(x=re_match.group(1), y=re_match.group(2)),
            velocity=Point(x=re_match.group(3), y=re_match.group(4)),
        )
