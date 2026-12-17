import importlib.util
import io
import os
import unittest
from unittest.mock import patch
from pathlib import Path

P=Path(__file__).resolve().parents[1]/"API.py"
S=importlib.util.spec_from_file_location("max_ai_api",P)
api=importlib.util.module_from_spec(S); S.loader.exec_module(api)

class MaxAIBridgeTests(unittest.TestCase):
 def test_missing_token_fails_closed(self):
  with patch.dict(os.environ,{"MAX_AI_TOKEN":""},clear=False):
   with self.assertRaises(api.MaxAIError): api.chat("hello")
 def test_remote_plain_http_is_rejected(self):
  env={"MAX_AI_TOKEN":"x"*32,"MAX_AI_CHAT_URL":"http://example.com/v1/chat"}
  with patch.dict(os.environ,env,clear=False):
   with self.assertRaises(api.MaxAIError): api.chat("hello")
 def test_invalid_message_rejected(self):
  with self.assertRaises(ValueError): api.chat(" ")
 def test_chat_uses_bearer_and_returns_answer(self):
  class Response:
   def __enter__(self): return self
   def __exit__(self,*args): pass
   def read(self,n): return b'{"answer":"GENE advice"}'
  env={"MAX_AI_TOKEN":"x"*32,"MAX_AI_CHAT_URL":"https://ai.example.test/v1/chat"}
  with patch.dict(os.environ,env,clear=False), patch.object(api.urllib.request,"urlopen",return_value=Response()) as call:
   self.assertEqual(api.chat("Review GENE"),"GENE advice")
   request=call.call_args.args[0]
   self.assertEqual(request.get_header("Authorization"),"Bearer "+"x"*32)
 def test_invalid_gateway_response_fails_closed(self):
  class Response:
   def __enter__(self): return self
   def __exit__(self,*args): pass
   def read(self,n): return b'{"unexpected":"field"}'
  env={"MAX_AI_TOKEN":"x"*32,"MAX_AI_CHAT_URL":"https://ai.example.test/v1/chat"}
  with patch.dict(os.environ,env,clear=False), patch.object(api.urllib.request,"urlopen",return_value=Response()):
   with self.assertRaises(api.MaxAIError): api.chat("Review GENE")
 def test_gene_advice_carries_no_apply_permission(self):
  with patch.object(api,"chat",return_value="proposal only") as mocked:
   self.assertEqual(api.gene_advice("Improve tournament profile"),"proposal only")
   prompt=mocked.call_args.args[0]
   self.assertIn("never execute code or apply mutations",prompt)

if __name__=="__main__": unittest.main()
