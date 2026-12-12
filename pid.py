import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt

    return pd, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Motivation

    How can a heater get a room from the current temperature (freezing) to a desired temperature (toasty)? One way is to compute the difference between the desired and the current temperature and use a PID (Proportional Integral Derivative) controller to turn that error into corrective action. Let's proceed towards understanding how a PID controller works by starting from a proportional (P) controller and then adding the other letters along the way.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Experiment 1: proportional control with no heat loss
    """)
    return


@app.cell
def assumptions(mo):
    mo.md(r"""
    Assumptions:
    * Initial temperature: $-5^{\circ}$ C
    * Desired temperature: $15^{\circ}$ C
    * One-minute control interval
    * No heat loss
    * $\alpha$: Full heater power raises temperature by $1.33^{\circ}$ C per minute
    * Proportional control only
    * $K_{p} = 0.05$
    * Heater output limited to $0–100\%$
    """)
    return


@app.cell
def parameters():
    desired = 15 # degree Celsius
    T_start = -5 # degree Celsius

    delta_t = 1 # control interval (minutes)

    alpha = 1.33 # degree Celsius per minute
    K_p = 0.05 # Proportional gain

    time_steps = 100
    return K_p, T_start, alpha, delta_t, desired, time_steps


@app.cell
def simulation(K_p, T_start, alpha, delta_t, desired, time_steps):
    its = []
    T_current = T_start
    for i in range(time_steps):
        e = desired - T_current
        u_raw = K_p * e
        u_limited = min( 1, max(0, u_raw) )
        update = alpha * u_limited * delta_t
        T_next = T_current + update
        its.append( (i, T_current, e, u_raw, u_limited, update, T_next) )
        T_current = T_next
    return (its,)


@app.cell
def dataframe(its, pd):
    df = (pd.DataFrame
        .from_records(its, columns=["i", 'T_current', "e", "u_raw", "u_limited", "update", "T_next"])
          [['i','T_current','u_limited']]
        .assign(u_percent = lambda df_: df_.u_limited * 100)
         )
    df
    return (df,)


@app.cell
def temperature_plot_exploration(desired, df):
    _ax = df.plot("i","T_current")

    _ax.set(
        title = "Room temperature over time",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    _ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _ax.legend()

    _ax.grid(visible=True, alpha=0.3)

    _ax
    return


@app.cell
def heater_plot_exploration(df):
    _ax = df.plot("i","u_percent")

    _ax.set(
        title = "Heater output over time",
        xlabel= "Time (minutes)",
        ylabel= r"Heat output ($\%$)",
    )

    _ax.set_ylim(0,100)

    _ax.grid(visible=True, alpha=0.3)

    _ax
    return


@app.cell
def combined_figure(desired, df, plt):
    fig, (temp_ax, heat_ax) = plt.subplots(
        nrows=1,
        ncols=2,
        figsize=(12,4)
    )

    df.plot(
       "i",
       "T_current",
       ax=temp_ax,
    )

    df.plot(
       "i",
       "u_percent",
       ax=heat_ax,
    )

    temp_ax.set(
        title = "Room temperature over time",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    temp_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    temp_ax.legend()

    temp_ax.grid(visible=True, alpha=0.3)

    heat_ax.set(
        title = "Heater output over time",
        xlabel= "Time (minutes)",
        ylabel= r"Heat output ($\%$)",
    )

    heat_ax.set_ylim(0,100)

    heat_ax.grid(visible=True, alpha=0.3)

    fig
    return


@app.cell
def _(K_p, alpha, beta, desired, mo):
    mo.md(f"""
    ## Experiment 2: proportional control with heat loss

    - Keep the same target, starting temperature, interval, heater model, and $K_p$.
    - Add constant heat loss of **{beta:.2f}°C per minute**.
    - Prediction:
        - proportional control will settle around **{desired - beta / (alpha * K_p):.2f}°C**.
        - Heater output percentage once it settles will be **{beta/alpha:.2%}**
            - This is the heater output percentage needed to offset the heat loss of **{beta:.2f}°C per minute**.
    """)
    return


@app.cell
def parameters_heat_loss():
    beta = 0.33
    return (beta,)


@app.cell
def simulation_heat_loss(pd):
    def simulate_with_heat_loss(initial_temp, 
                 desired_temp, 
                 control_interval, 
                 max_heating_rate, 
                 proportional_gain, 
                 heat_loss, 
                 iterations
                ):
        its = []
        T_current = initial_temp
        for i in range(iterations):
            e = desired_temp - T_current
            u_raw = proportional_gain * e
            u_limited = min( 1, max(0, u_raw) )
            update = ( max_heating_rate* u_limited - heat_loss ) * control_interval
            T_next = T_current + update
            its.append( (i, T_current, e, u_raw, u_limited, update, T_next) )
            T_current = T_next

        return (pd.DataFrame
            .from_records(its, columns=["i", 'T_current', "e", "u_raw", "u_limited", "update", "T_next"])
               )

    return (simulate_with_heat_loss,)


@app.cell
def _(
    K_p,
    T_start,
    alpha,
    beta,
    delta_t,
    desired,
    simulate_with_heat_loss,
    time_steps,
):
    df_heat_loss = simulate_with_heat_loss(
        initial_temp=T_start, 
        desired_temp=desired,
        control_interval=delta_t,
        max_heating_rate=alpha,
        proportional_gain=K_p,
        heat_loss=beta,
        iterations=time_steps
    )
    df_heat_loss
    return (df_heat_loss,)


@app.cell
def _(desired, df, df_heat_loss, plt):
    _fig, (_temp_ax, _temp_heat_loss_ax) = plt.subplots(
        nrows=1,
        ncols=2,
        figsize=(12,4)
    )

    df.plot(
       "i",
       "T_current",
       ax=_temp_ax,
    )

    df_heat_loss.plot(
       "i",
       "T_current",
       ax=_temp_heat_loss_ax,
    )

    _temp_ax.set(
        title = "Room temperature over time",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    _temp_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_ax.legend()

    _temp_ax.grid(visible=True, alpha=0.3)

    _temp_heat_loss_ax.set(
        title = "Room temperature over time (with heat loss)",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    _temp_heat_loss_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_heat_loss_ax.legend()

    _temp_heat_loss_ax.grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Experiment 3: P + I control with heat loss

    Keep track of accumulated error over the time the controller has been operating. Use the accumulated error as another dial to impact the heat output.
    """)
    return


@app.cell
def parameters_proportional_integral():
    K_i = 0.005 # per degree minute
    return (K_i,)


@app.cell
def _(pd):
    def simulate_proportional_integral(
        initial_temp, 
        desired_temp, 
        control_interval, 
        max_heating_rate, 
        proportional_gain, 
        heat_loss,
        integral_gain,
        cume_error,
        iterations
    ):
        its = []
        T_current = initial_temp
        for i in range(iterations):
            e = desired_temp - T_current
            u_raw = proportional_gain * e + integral_gain * cume_error
            u_limited = min( 1, max(0, u_raw) )
            update = ( (max_heating_rate * u_limited ) - heat_loss ) * control_interval
            T_next = T_current + update
            its.append( (i, T_current, e, u_raw, u_limited, update, cume_error, T_next) )
            T_current = T_next
            cume_error += e*control_interval

        return (pd.DataFrame
            .from_records(its, columns=["i", 'T_current', "e", "u_raw", "u_limited", "update", "cume_error", "T_next"])
               )

    return (simulate_proportional_integral,)


@app.cell
def _(
    K_i,
    K_p,
    T_start,
    alpha,
    beta,
    delta_t,
    desired,
    simulate_proportional_integral,
    time_steps,
):
    df_proportional_integral = simulate_proportional_integral(
        initial_temp=T_start, 
        desired_temp=desired,
        control_interval=delta_t,
        max_heating_rate=alpha,
        proportional_gain=K_p,
        heat_loss=beta,
        integral_gain=K_i,
        cume_error=0,
        iterations=time_steps
    ).assign(u_percent = lambda df_: df_.u_limited.mul(100))
    df_proportional_integral
    return (df_proportional_integral,)


@app.cell
def _(desired, df_heat_loss, df_proportional_integral, plt):
    _fig, (_temp_heat_loss_ax, _temp_prop_integral_ax) = plt.subplots(
        nrows=1,
        ncols=2,
        figsize=(12,4)
    )

    df_heat_loss.plot(
       "i",
       "T_current",
       ax=_temp_heat_loss_ax,
    )

    _temp_heat_loss_ax.set(
        title = "Room temperature over time (with heat loss)",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    _temp_heat_loss_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_heat_loss_ax.legend()

    _temp_heat_loss_ax.grid(visible=True, alpha=0.3)

    df_proportional_integral.plot(
       "i",
       "T_current",
       ax=_temp_prop_integral_ax,
    )

    _temp_prop_integral_ax.set(
        title = "Room temperature over time (with heat loss) - P+I control",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    _temp_prop_integral_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_prop_integral_ax.legend()

    _temp_prop_integral_ax.grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell
def _(df_proportional_integral, plt):
    _fig, _axes = plt.subplots(1,3,figsize=(14,4))

    df_proportional_integral.plot(
       "i",
       "u_percent",
       ax=_axes[0],
    )

    df_proportional_integral.plot(
       "i",
       "cume_error",
       ax=_axes[1],
    )

    (df_proportional_integral
        .assign(u_raw_percent = lambda df_: df_.u_raw.mul(100))
        .plot(
            "i",
            "u_raw_percent",
            ax=_axes[2],
        )
    )

    _axes[0].set(
        title = "Heater output over time",
        xlabel= "Time (minutes)",   
        ylabel= r"Heat output ($\%$)",
    )

    _axes[0].set_ylim(0,100)

    _axes[0].grid(visible=True, alpha=0.3)

    _axes[1].set(
        title = "Cumulative error over time",
        xlabel= "Time (minutes)",   
        ylabel= r"Cumulative error ($\circ$-minutes)",
    )

    _axes[1].grid(visible=True, alpha=0.3)

    _axes[2].set(
        title = "Raw controller output over time",
        xlabel= "Time (minutes)",   
        ylabel= r"Raw controller output ($\%$)",
    )

    _axes[2].set_ylim(-50,150)

    _axes[2].grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Experiment 4: P+I control with anti-windup
    """)
    return


@app.cell
def _(pd):
    def control_step(
        current_temperature, 
        target_temperature, 
        control_interval, 
        max_heating_rate,
        proportional_gain,
        heat_loss,
        integral_gain,
        cumulative_error,
    ):
        e = target_temperature - current_temperature
        u_raw = proportional_gain * e + integral_gain * cumulative_error
        u_limited = min( 1, max(0, u_raw) )
        update = ( (max_heating_rate * u_limited ) - heat_loss ) * control_interval
        return e, u_raw, u_limited, update

    def simulate_proportional_integral_anti_windup(
        initial_temp, 
        desired_temp, 
        control_interval, 
        max_heating_rate, 
        proportional_gain, 
        heat_loss,
        integral_gain,
        cume_error,
        iterations
    ):
        its = []
        T_current = initial_temp
        for i in range(iterations):
            e, u_raw, u_limited, update = control_step(
                T_current, 
                desired_temp, 
                control_interval, 
                max_heating_rate, 
                proportional_gain,
                heat_loss,
                integral_gain,
                cume_error,
            )
            T_next = T_current + update
            its.append( (i, T_current, e, u_raw, u_limited, update, cume_error, T_next) )
            T_current = T_next

            cume_error_update = e*control_interval

            # Calculate the raw output that the tentative integral would produce.
            e_next, u_raw_next, _, _ = control_step(
                T_current, 
                desired_temp, 
                control_interval, 
                max_heating_rate, 
                proportional_gain,
                heat_loss,
                integral_gain,
                cume_error + cume_error_update,
            )

            # Reject the integral update if that tentative output would saturate in the same direction as the error.
            if u_raw_next >= 1 and e_next >= 0:
                cume_error_update = 0
            elif u_raw_next <= 0 and e_next <= 0:
                cume_error_update = 0
            else:
                cume_error += cume_error_update

        return (pd.DataFrame
            .from_records(its, columns=["i", 'T_current', "e", "u_raw", "u_limited", "update", "cume_error", "T_next"])
               )

    return (simulate_proportional_integral_anti_windup,)


@app.cell
def _(
    K_i,
    K_p,
    T_start,
    alpha,
    beta,
    delta_t,
    desired,
    simulate_proportional_integral_anti_windup,
    time_steps,
):
    df_proportional_integral_anti_windup = simulate_proportional_integral_anti_windup(
        initial_temp=T_start, 
        desired_temp=desired,
        control_interval=delta_t,
        max_heating_rate=alpha,
        proportional_gain=K_p,
        heat_loss=beta,
        integral_gain=K_i,
        cume_error=0,
        iterations=time_steps
    ).assign(u_percent = lambda df_: df_.u_limited.mul(100))
    df_proportional_integral_anti_windup
    return (df_proportional_integral_anti_windup,)


@app.cell
def _(
    desired,
    df_proportional_integral,
    df_proportional_integral_anti_windup,
    plt,
):
    _fig, (_temp_prop_integral_ax, _temp_prop_integral_anti_windup_ax) = plt.subplots(
        nrows=1,
        ncols=2,
        figsize=(12,4)
    )

    df_proportional_integral.plot(
       "i",
       "T_current",
       ax=_temp_prop_integral_ax,
    )

    _temp_prop_integral_ax.set(
        title = "Room temperature over time (with heat loss) \n P+I control",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    _temp_prop_integral_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_prop_integral_ax.legend()

    _temp_prop_integral_ax.grid(visible=True, alpha=0.3)

    df_proportional_integral_anti_windup.plot(
       "i",
       "T_current",
       ax=_temp_prop_integral_anti_windup_ax,
    )

    _temp_prop_integral_anti_windup_ax.set(
        title = "Room temperature over time (with heat loss) \n P+I control Anti Windup",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    _temp_prop_integral_anti_windup_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_prop_integral_anti_windup_ax.legend()

    _temp_prop_integral_anti_windup_ax.grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell
def _(df_proportional_integral_anti_windup, plt):
    _fig, _axes = plt.subplots(1,3,figsize=(14,4))

    df_proportional_integral_anti_windup.plot(
       "i",
       "u_percent",
       ax=_axes[0],
    )

    df_proportional_integral_anti_windup.plot(
       "i",
       "cume_error",
       ax=_axes[1],
    )

    (df_proportional_integral_anti_windup
        .assign(u_raw_percent = lambda df_: df_.u_raw.mul(100))
        .plot(
            "i",
            "u_raw_percent",
            ax=_axes[2],
        )
    )

    _axes[0].set(
        title = "Heater output over time \n P+I Control Anti Windup",
        xlabel= "Time (minutes)",   
        ylabel= r"Heat output ($\%$)",
    )

    _axes[0].set_ylim(0,100)

    _axes[0].grid(visible=True, alpha=0.3)

    _axes[1].set(
        title = "Cumulative error over time \n P+I Control Anti Windup",
        xlabel= "Time (minutes)",   
        ylabel= r"Cumulative error ($\circ$-minutes)",
    )

    _axes[1].grid(visible=True, alpha=0.3)

    _axes[2].set(
        title = "Raw controller output over time \n P+I Control Anti Windup",
        xlabel= "Time (minutes)",   
        ylabel= r"Raw controller output ($\%$)",
    )

    _axes[2].set_ylim(-50,150)

    _axes[2].grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell(hide_code=True)
def experiment_5_derivative(mo):
    mo.md(r"""
    ## Experiment 5 - Tapping on the derivative brakes

    - same heat-loss model as Experiment 4;
    - same Kₚ, Kᵢ, and anti-windup rule;
    - add derivative action based on the change in error;
    - initialize the previous error so the first derivative contribution is zero;
    - prediction: D should act like a brake and reduce overshoot.
    """)
    return


@app.cell
def parameters_derivative():
    K_d = 0.1
    return (K_d,)


@app.cell
def simulate_pid(pd):
    def control_step_pid(
        current_temperature, 
        target_temperature, 
        control_interval, 
        max_heating_rate,
        proportional_gain,
        heat_loss,
        integral_gain,
        cumulative_error,
        derivative_gain,
        previous_error,
    ):
        e = target_temperature - current_temperature
        error_rate = ( e - previous_error ) / control_interval
        u_raw = proportional_gain * e + integral_gain * cumulative_error + derivative_gain * error_rate
        u_limited = min( 1, max(0, u_raw) )
        update = ( (max_heating_rate * u_limited ) - heat_loss ) * control_interval
        return e, error_rate, u_raw, u_limited, update

    def simulate_proportional_integral_derivative_anti_windup(
        initial_temp, 
        desired_temp, 
        control_interval, 
        max_heating_rate, 
        proportional_gain, 
        heat_loss,
        integral_gain,
        cume_error,
        derivative_gain,
        iterations
    ):
        its = []
        T_current = initial_temp
        previous_error = desired_temp - initial_temp
        for i in range(iterations):
            e, error_rate, u_raw, u_limited, update = control_step_pid(
                T_current, 
                desired_temp, 
                control_interval, 
                max_heating_rate, 
                proportional_gain,
                heat_loss,
                integral_gain,
                cume_error,
                derivative_gain,
                previous_error,
            )
            T_next = T_current + update
            its.append( (i, T_current, e, error_rate, u_raw, u_limited, update, cume_error, T_next) )
            T_current = T_next

            cume_error_update = e*control_interval
            previous_error = e

            # Calculate the raw output that the update will produce.
            e_next, _, u_raw_next, _, _ = control_step_pid(
                T_current, 
                desired_temp, 
                control_interval, 
                max_heating_rate, 
                proportional_gain,
                heat_loss,
                integral_gain,
                cume_error + cume_error_update,
                derivative_gain,
                e,
            )

            # Reject the update if that tentative output would saturate in the same direction as the error.
            if u_raw_next >= 1 and e_next >= 0:
                cume_error_update = 0
            elif u_raw_next <= 0 and e_next <= 0:
                cume_error_update = 0
            else:
                cume_error += cume_error_update

        return (pd.DataFrame
            .from_records(its, columns=["i", "T_current", "e", "error_rate", "u_raw", "u_limited", "update", "cume_error", "T_next"])
               )

    return (simulate_proportional_integral_derivative_anti_windup,)


@app.cell
def run_pid(
    K_d,
    K_i,
    K_p,
    T_start,
    alpha,
    beta,
    delta_t,
    desired,
    simulate_proportional_integral_derivative_anti_windup,
    time_steps,
):
    df_pid = simulate_proportional_integral_derivative_anti_windup(
        initial_temp=T_start,
        desired_temp=desired,
        control_interval=delta_t,
        max_heating_rate=alpha,
        proportional_gain=K_p,
        heat_loss=beta,
        integral_gain=K_i,
        cume_error=0,
        derivative_gain=K_d,
        iterations=time_steps,
    )
    df_pid
    return (df_pid,)


@app.cell
def pid_contributions(K_d, K_i, K_p, df_pid):
    df_pid_contributions = df_pid.assign(
        p_percent = lambda df_: df_['e'].mul(K_p*100),
        i_percent = lambda df_: df_['cume_error'].mul(K_i*100),
        d_percent = lambda df_: df_['error_rate'].mul(K_d*100),
    )
    df_pid_contributions.head(n=5)
    return (df_pid_contributions,)


@app.cell
def compare_piaw_pidaw_trajectories(
    desired,
    df_pid,
    df_proportional_integral_anti_windup,
    plt,
):
    _fig, (_temp_prop_integral_anti_windup_ax, _temp_pid_anti_windup_ax) = plt.subplots(
        nrows=1,
        ncols=2,
        figsize=(12,4),
        layout="constrained",
        sharey=True,
    )

    df_proportional_integral_anti_windup.plot(
       "i",
       "T_current",
       ax=_temp_prop_integral_anti_windup_ax,
    )

    _temp_prop_integral_anti_windup_ax.set(
        title = "Room temperature over time (with heat loss) \n P+I control Anti Windup",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )

    _temp_prop_integral_anti_windup_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_prop_integral_anti_windup_ax.legend()

    _temp_prop_integral_anti_windup_ax.grid(visible=True, alpha=0.3)

    df_pid.plot(
       "i",
       "T_current",
       ax=_temp_pid_anti_windup_ax,
    )

    _temp_pid_anti_windup_ax.set(
        title = "Room temperature over time (with heat loss) \n P+I+D control Anti Windup",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )
    _temp_pid_anti_windup_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_pid_anti_windup_ax.legend()

    _temp_pid_anti_windup_ax.grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell
def _(df_pid_contributions, plt):
    _fig, _axes = plt.subplots(
        1,
        3,
        figsize=(14, 4),
        layout="constrained",
    )

    df_pid_contributions.plot(
       "i",
       "p_percent",
       ax=_axes[0],
    )

    df_pid_contributions.plot(
       "i",
       "i_percent",
       ax=_axes[1],
    )

    df_pid_contributions.plot(
       "i",
       "d_percent",
       ax=_axes[2],
    )

    _axes[0].set(
        title = "P contribution",
    )
    _axes[0].set_ylim(-40,100)
    _axes[0].grid(visible=True, alpha=0.3)

    _axes[1].set(
        title = "I contribution",    
    )
    _axes[1].set_ylim(0,100)
    _axes[1].grid(visible=True, alpha=0.3)

    _axes[2].set(
        title = "D contribution",    
    )
    _axes[2].set_ylim(-10,10)
    _axes[2].grid(visible=True, alpha=0.3)

    _fig.supylabel("Controller contribution (%)")
    _fig.supxlabel("Time (minutes)")

    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Experiment 6: P+D control with heat loss

    - same heat-loss model;
    - same Kₚ;
    - Kᵢ = 0;
    - same K_d;
    - prediction: D may reduce overshoot, and there should be no integral windup.
    """)
    return


@app.cell
def _(
    K_d,
    K_p,
    T_start,
    alpha,
    beta,
    delta_t,
    desired,
    simulate_proportional_integral_derivative_anti_windup,
    time_steps,
):
    df_pd = simulate_proportional_integral_derivative_anti_windup(
        initial_temp=T_start,
        desired_temp=desired,
        control_interval=delta_t,
        max_heating_rate=alpha,
        proportional_gain=K_p,
        heat_loss=beta,
        integral_gain=0,
        cume_error=0,
        derivative_gain=K_d,
        iterations=time_steps,
    )
    df_pd
    return (df_pd,)


@app.cell
def _(desired, df_pd, df_pid, plt):
    _fig, (_temp_pid_anti_windup_ax, _temp_pd_ax) = plt.subplots(
        nrows=1,
        ncols=2,
        figsize=(12,4),
        layout="constrained",
        sharey=True,
    )

    df_pid.plot(
       "i",
       "T_current",
       ax=_temp_pid_anti_windup_ax,
    )

    _temp_pid_anti_windup_ax.set(
        title = "Room temperature over time (with heat loss) \n P+I+D control Anti Windup",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )
    _temp_pid_anti_windup_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_pid_anti_windup_ax.legend()

    _temp_pid_anti_windup_ax.grid(visible=True, alpha=0.3)

    df_pd.plot(
       "i",
       "T_current",
       ax=_temp_pd_ax,
    )

    _temp_pd_ax.set(
        title = "Room temperature over time (with heat loss) \n PD control",
        xlabel= "Time (minutes)",
        ylabel= r"Temperature ($\circ$C)",
    )
    _temp_pd_ax.axhline(
        desired, 
        color="red",
        linestyle="--",
        label="Desired temperature",
    )
    _temp_pd_ax.legend()

    _temp_pd_ax.grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Comparing the three control strategies we see that:

    - P responds to current error but leaves steady-state error.
    - D changes the transient path but does not remove steady-state error.
    - I removes steady-state error but can cause windup and overshoot and oscillation.
    """)
    return


@app.cell
def _(desired, df_heat_loss, df_pd, df_pid, plt):
    _fig, _ax = plt.subplots(
       figsize=(7, 4),
       layout="constrained",
    )

    df_heat_loss.plot(
       "i",
       "T_current",
       ax=_ax,
       label="P-only",
    )

    df_pd.plot(
       "i",
       "T_current",
       ax=_ax,
       label="P+D",
    )

    df_pid.plot(
       "i",
       "T_current",
       ax=_ax,
       label="P+I+D",
    )

    _ax.axhline(
       desired,
       color="red",
       linestyle="--",
       label="Desired temperature",
    )

    _ax.set(
       title="P-only versus P+D versus P+I+D control",
       xlabel="Time (minutes)",
       ylabel="Temperature (°C)",
    )

    _ax.legend()
    _ax.grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Experiment 7: lower integral gain

    - same plant and controller structure as Experiment 5;
    - same Kₚ and K_d;
    - change Kᵢ from 0.005 to 0.0025;
    - prediction: slower correction, less integral buildup, and lower overshoot.
    """)
    return


@app.cell
def parameters_lower_integral_gain():
    K_i_lower = 0.0025
    return (K_i_lower,)


@app.cell
def _(
    K_d,
    K_i_lower,
    K_p,
    T_start,
    alpha,
    beta,
    delta_t,
    desired,
    simulate_proportional_integral_derivative_anti_windup,
    time_steps,
):
    df_pid_lower_K_i = simulate_proportional_integral_derivative_anti_windup(
        initial_temp=T_start,
        desired_temp=desired,
        control_interval=delta_t,
        max_heating_rate=alpha,
        proportional_gain=K_p,
        heat_loss=beta,
        integral_gain=K_i_lower,
        cume_error=0,
        derivative_gain=K_d,
        iterations=time_steps,
    )
    df_pid_lower_K_i
    return (df_pid_lower_K_i,)


@app.cell
def _(K_i, K_i_lower, desired, df_pid, df_pid_lower_K_i, plt):
    _fig, _ax = plt.subplots(
       figsize=(7, 4),
       layout="constrained",
    )

    df_pid.plot(
       "i",
       "T_current",
       ax=_ax,
       label=f"P+I+D with K_i={K_i}",
    )

    df_pid_lower_K_i.plot(
       "i",
       "T_current",
       ax=_ax,
       label=f"P+I+D with K_i={K_i_lower}",
    )

    _ax.axhline(
       desired,
       color="red",
       linestyle="--",
       label="Desired temperature",
    )

    _ax.set(
       title="Effect of lowering the integral gain",
       xlabel="Time (minutes)",
       ylabel="Temperature (°C)",
    )

    _ax.legend()
    _ax.grid(visible=True, alpha=0.3)

    _fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The lower $K_i$ peaks later and at a lower temperature. After 100 minutes, it is closer to our target temperature than the controller with the initial $K_i$.
    """)
    return


@app.cell
def _(K_i, K_i_lower, df_pid, df_pid_lower_K_i, pd):
    peak_summary = pd.DataFrame(
       [
           {
               "controller": f"P+I+D, Ki={K_i}",
               "peak_temperature": df_pid["T_current"].max(),
               "time_of_peak": df_pid.loc[
                   df_pid["T_current"].idxmax(), "i"
               ],
           },
           {
               "controller": f"P+I+D, Ki={K_i_lower}",
               "peak_temperature": df_pid_lower_K_i["T_current"].max(),
               "time_of_peak": df_pid_lower_K_i.loc[
                   df_pid_lower_K_i["T_current"].idxmax(), "i"
               ],
           },
       ]
    )
    peak_summary
    return


if __name__ == "__main__":
    app.run()
