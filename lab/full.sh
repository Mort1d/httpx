# These tests reach real hosts, real DNS names or the ASN service, so they are left out.
SKIP='^(TestDo|TestRunner_probeall_targets|TestRunner_probeall_targets_with_port|TestRunner_asn_targets|TestRunner_countTargetFromRawTarget|TestPathWithQueryLeaveDefaultPorts)$'
export GOPROXY=off GOFLAGS=-mod=readonly
ip -br addr; ip route
go test -count=1 -json -skip "$SKIP" ./... > full.json
echo "go test exit $?"
