import unittest

# テスト対象となる関数の定義
def kisuu_guusuu_hantei(num: int) -> str:
    if num % 2 == 0:
        return "偶数"
    else:
        return "奇数"

# unittestをするためのクラスを定義する
# クラスはTestから始まる必要がある
class TestKisuuGusuu(unittest.TestCase):
    # メソッドにも，testから始める必要がある
    def test_2_guusuu(self):
        self.assertEqual(kisuu_guusuu_hantei(2), "偶数")

    def test_3_kisuu(self):
        self.assertEqual(kisuu_guusuu_hantei(3)  , '奇数')
    
    def test_2_kisuu(self):
        # 想定していた結果と違った場合はAssertionErrorが戻ってくる
        self.assertEqual(kisuu_guusuu_hantei(2)  , '奇数') # あえて違うものにする

unittest.main()
