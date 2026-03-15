import unittest
from chatbot import get_response
import random

class TestChatbot(unittest.TestCase):
    def test_greetings(self):
        patterns = ['hello', 'hi', 'hey']
        expected_responses = ["Hello!", "Hi there!", "Hey!"]
        for p in patterns:
            resp = get_response(p)
            self.assertIn(resp, expected_responses)
            
    def test_bye(self):
        patterns = ['bye', 'exit', 'quit']
        expected_responses = ["Goodbye!", "See you later!", "Bye!"]
        for p in patterns:
            resp = get_response(p)
            self.assertIn(resp, expected_responses)

    def test_unknown(self):
        resp = get_response("sdlkfjsdlkfjsd")
        # Since '.*' matches everything, it should return one of the fallback responses
        fallback_responses = ["I'm sorry, I don't understand that.", "Can you please rephrase?", "I'm still learning."]
        self.assertIn(resp, fallback_responses)

if __name__ == '__main__':
    unittest.main()
