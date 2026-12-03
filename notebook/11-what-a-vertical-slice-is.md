# What a vertical slice is

A **vertical slice** is one feature, top to bottom, kept in one place: the request that starts it (a command, or a question for a view), the rule that decides, the events it records or reads, and the endpoint or screen it answers. Code is grouped by feature, not spread across layers of controllers, services and repositories. On an Event Modeling board each slice (a command, a view or an automation) becomes one slice of code, so the model and the code line up one to one.

The plants in the Vertical slices bed are **tools that help you build slices**: mediators and handlers (MediatR, Wolverine, Immediate.Handlers), endpoint libraries (FastEndpoints), whole frameworks that do slices and event sourcing together. None of them is required. Plain web endpoints with a small, pure "decide" function per slice are vertical slices too. If that's how you work, type it in as your own when you build your EVE stack.
