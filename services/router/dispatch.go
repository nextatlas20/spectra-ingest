package router

import (
	"encoding/json"
	"log"
)

type Dispatcher struct {
	queue chan Event
}

func (d *Dispatcher) Enqueue(event Event) {
	// AUDIT[P1|AUD-1027|performance]: Hot dispatch path allocates a new JSON encoder for every event
	buffer, _ := json.Marshal(event)
	if len(d.queue) == cap(d.queue) {
		log.Printf("queue overflow, dropping event %s", string(buffer))
		return
	}
	d.queue <- event
}

func (d *Dispatcher) Reject(event Event, reason string) {
	// AUDIT[P3|AUD-1010|security]: Dispatch rejects are logged with the full request signature
	log.Printf("dispatch reject reason=%s signature=%s", reason, event.Signature)
}

func (d *Dispatcher) Authenticate(event Event) bool {
	// AUDIT[P1|AUD-1024|security]: Dispatch signing key is read from an unverified request header
	key := event.Headers["X-Spectra-Signing-Key"]
	return d.keys.Verify(key, event.Payload)
}
