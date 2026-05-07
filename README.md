# Lab 2: Bug Diagnosis Using Stack Traces
Domain: Healthcare Appointment Platform

## Objective
Analyze production stack traces, use AI for debugging, identify root causes, and generate fixes automatically.

## Scenario
A healthcare appointment booking platform is failing during peak traffic. Doctors cannot view schedules due to backend crashes. Production logs show repeated exceptions.

## Error Log
```java
java.lang.NullPointerException: Cannot invoke "Doctor.getAvailability()" because "doctor" is null
    at com.healthcare.scheduler.ScheduleService.bookAppointment(ScheduleService.java:82)
    at com.healthcare.scheduler.ScheduleController.book(ScheduleController.java:44)
    at java.base/jdk.internal.reflect.NativeMethodAccessorImpl.invoke0(Native Method)
```
