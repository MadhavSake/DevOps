import unittest

from config_check import validate


class TestValidate(unittest.TestCase):
    def good(self, **changes):
        config = {"name": "web", "port": 8080, "replicas": 3, "env": "prod"}
        config.update(changes)
        return config

    def test_valid_config_has_no_problems(self):
        self.assertEqual(validate(self.good()), [])

    def test_empty_name(self):
        self.assertTrue(any("name" in p for p in validate(self.good(name=""))))

    def test_port_as_string_is_rejected(self):
        self.assertTrue(any("port" in p for p in validate(self.good(port="8080"))))

    def test_port_out_of_range(self):
        self.assertTrue(any("port" in p for p in validate(self.good(port=70000))))

    def test_bool_is_not_a_number(self):
        self.assertTrue(any("replicas" in p for p in validate(self.good(replicas=True))))

    def test_unknown_env(self):
        self.assertTrue(any("env" in p for p in validate(self.good(env="qa"))))

    def test_prod_needs_two_replicas(self):
        self.assertTrue(any("prod" in p for p in validate(self.good(replicas=1))))

    def test_dev_may_have_one_replica(self):
        self.assertEqual(validate(self.good(env="dev", replicas=1)), [])

    def test_not_a_mapping(self):
        self.assertEqual(len(validate(["a", "b"])), 1)


if __name__ == "__main__":
    unittest.main()
