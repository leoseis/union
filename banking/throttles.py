from rest_framework.throttling import SimpleRateThrottle


class TenPerTenSecondsThrottle(SimpleRateThrottle):
    scope = "ten_per_ten_seconds"
    rate = "10/10sec"
    def parse_rate(self, rate):
        number, period = rate.split("/")
        return int(number), 10