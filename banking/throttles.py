from rest_framework.throttling import SimpleRateThrottle


class TenPerTenSecondsThrottle(SimpleRateThrottle):

    scope = "ten_per_ten_seconds"
    rate = "10/10sec"

    def parse_rate(self, rate):
        number, period = rate.split("/")
        return int(number), 10

    def get_cache_key(self, request, view):
        # Identify the client by IP address
        ident = self.get_ident(request)

        # Generate a unique cache key for this client
        return self.cache_format % {
            "scope": self.scope,
            "ident": ident
        }