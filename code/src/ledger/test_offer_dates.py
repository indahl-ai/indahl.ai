import datetime as d, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import offer_dates as o
T = lambda y, m, day, h=12: d.datetime(y, m, day, h, tzinfo=o.ET)
class Dates(unittest.TestCase):
    def test_the_real_page_that_fooled_us(self):
        h = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'testdata/buy_page_20270101.html'), encoding='utf-8').read()
        self.assertEqual(o.past(h, T(2026, 12, 31, 23)), []); got = o.past(h, T(2027, 1, 1, 0)); self.assertEqual(len(got), 1); self.assertIn('second kit', got[0])
    def test_an_offer_still_running_is_quiet(self): self.assertEqual(o.past('<p>Through Jan. 31: two for one.</p>', T(2027, 1, 1)), [])
    def test_no_year_means_the_nearest_one(self):
        self.assertEqual(o.past('Ends December 31.', T(2026, 12, 20)), []); self.assertEqual(len(o.past('Ends December 31.', T(2027, 1, 2))), 1); self.assertEqual(o.past('Until January 5', T(2026, 12, 30)), [])
    def test_a_year_is_believed(self): self.assertEqual(len(o.past('until March 3, 2026', T(2027, 1, 1))), 1); self.assertEqual(o.past('until March 3, 2028', T(2027, 1, 1)), [])
    def test_tags_scripts_and_odd_spaces(self): self.assertEqual(len(o.past('<b>Through</b>&nbsp;Dec.\n31', T(2027, 1, 2))), 1); self.assertEqual(o.past('<script>var x="Through Dec. 31"</script><style>/* until Dec 1 */</style>', T(2027, 1, 2)), [])
    def test_ordinary_words_are_left_alone(self): self.assertEqual(o.past('You may play until 31 stamps. March 14 is pi day. Walk through May flowers.', T(2027, 6, 1)), [])
    def test_an_impossible_date_is_reported_not_crashed(self): self.assertEqual(len(o.past('Until February 31', T(2027, 1, 1))), 1)
    def test_the_pages_it_opens(self): self.assertNotIn('https://quantumplaykit.com/gift', o.PAGES); self.assertTrue(any('kits' in u or 'kit=' in u for u in o.PAGES), 'the any-five page sells too'); self.assertTrue(any('calculusplaykit.com' in u for u in o.PAGES), 'one kit home stands for the 29 that share its sale box')
if __name__ == '__main__': unittest.main()
