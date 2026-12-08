"""Команда sgn должна читать память по адресу из регистра."""

import unittest

from tests.test_machine import run_example


class SignTests(unittest.TestCase):
    def test_three_signs(self):
        machine = run_example("sign.yaml")
        self.assertEqual(list(machine.dump(300, 302).values()), [-25, 0, 42])
        self.assertEqual(list(machine.dump(320, 322).values()), [-1, 0, 1])
