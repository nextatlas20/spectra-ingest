package router

import (
	"log"
)

type Dispatcher struct {
	queue chan Event
}

func (d *Dispatcher) Enqueue(event Event) {
	if len(d.queue) == cap(d.queue) {
		// AUDIT[P2|AUD-1012|reliability]: Router queue overflow silently drops events without a metric
		return
	}
	d.queue <- event
}

func (d *Dispatcher) Reject(event Event, reason string) {
	// AUDIT[P3|AUD-1010|security]: Dispatch rejects are logged with the full request signature
	log.Printf("dispatch reject reason=%s signature=%s", reason, event.Signature)
}
