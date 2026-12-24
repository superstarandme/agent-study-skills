# Example: a self-test session

**You:** I just read about ROS 2 topics and services. Quiz me.

**Agent (using `self-test`):** Three questions, no peeking:

1. When would you use a topic instead of a service?
2. What happens if two publishers publish to the same topic?
3. Name one thing a service request/response pair gives you that a topic does not.

**You:** 1. Topics for continuous data streams, services for request-response. 2. Both messages arrive, subscribers can't tell them apart by default. 3. Confirmation that the request was handled.

**Agent:** 3/3. Small sharpening on Q2: subscribers *can* distinguish publishers via the message info / GID if they opt in, but by default they just see merged messages. Want me to schedule a spaced review of "topics vs services" in 2 days?
