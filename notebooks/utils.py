import matplotlib.pyplot as plt
import numpy as np

TOL_BRIGHT_20 = [
    "#4477AA",  # blue
    "#66CCEE",  # cyan
    "#228833",  # green
    "#CCBB44",  # mustard
    "#EE6677",  # red
    "#AA3377",  # purple
    "#BBBBBB",  # grey
    "#77AADD",  # light blue
    "#EE8866",  # orange
    "#EEDD88",  # pale yellow
    "#FFAABB",  # pink
    "#99DDFF",  # sky blue
    "#44AA99",  # teal
    "#117733",  # dark green
    "#332288",  # indigo
    "#DDCC77",  # sand
    "#CC6677",  # rose
    "#88CCAA",  # mint
    "#999933",  # olive
    "#882255",  # burgundy
]


def set_notebook_plot_defaults():
    """Apply compact, publication-sized defaults to future notebook plots."""
    plt.rcParams.update(
        {
            "font.size": 6,
            "axes.titlesize": 6,
            "axes.labelsize": 6,
            "xtick.labelsize": 6,
            "ytick.labelsize": 6,
            "legend.fontsize": 6,
            "figure.titlesize": 6,
            "lines.linewidth": 0.5,
            "figure.figsize": (9 / 2.54, 6 / 2.54),
            "figure.dpi": 150,
            "savefig.dpi": 150,
            "xtick.major.size": 1,
            "ytick.major.size": 1,
            "figure.constrained_layout.use": True,
        }
    )


def save_compressed(ds, path):
    """Write a dataset to NetCDF with zlib compression on all data variables."""
    encoding = {
        name: {"zlib": True, "complevel": 4, "shuffle": True} for name in ds.data_vars
    }
    ds.to_netcdf(path, encoding=encoding)


def get_model_linestyles(ds, mdl_list):
    """Dashed line for models without a nitrogen cycle (nVeg is zero), solid otherwise."""
    return {
        mdl: "--" if ds["nVeg"].sel(model=mdl).sum() == 0 else "-" for mdl in mdl_list
    }


def set_shared_ylim(axs_row, y_min, y_max):
    """Apply the same y-axis range, with 5% padding, to all panels of one variable."""
    if not (np.isfinite(y_min) and np.isfinite(y_max)):
        return

    y_range = y_max - y_min
    if y_range == 0:
        y_range = abs(y_min) * 0.1 or 1.0

    for ax in axs_row:
        ax.set_ylim(y_min - y_range * 0.05, y_max + y_range * 0.05)


def plot_multi_model_mean_std(ax, da):
    """Plot the multi-model mean and ±1 SD, ignoring models without valid values."""
    da_valid = da.dropna(dim="model", how="all")
    if da_valid.sizes["model"] == 0:
        return

    mean = da_valid.mean(dim="model", skipna=False)
    std = da_valid.std(dim="model", skipna=False)

    ax.plot(da.time, mean, color="black", linewidth=1.5, label="multi-model mean")
    ax.fill_between(
        da.time,
        mean - std,
        mean + std,
        color="black",
        alpha=0.15,
        label="±1 SD",
        linewidth=0,
    )


def plot_vars_by_exp(
    ds, exp_list, var_list, delta=False, mean_std=False, save_path=None
):
    """Plot variables (rows) by experiment (columns), one line per model.

    delta: plot change relative to 2015 (SSP experiments) or 1850 (others).
    mean_std: add the multi-model mean and ±1 SD.
    save_path: optional PNG path to save the figure to.
    """
    mdl_list = ds.model.data
    colors = TOL_BRIGHT_20
    col = len(exp_list)
    row = len(var_list)

    fig, axs = plt.subplots(
        row,
        col,
        figsize=(3.5 * col / 2.54, 3.5 * row / 2.54),
        squeeze=False,
    )
    linestyles = get_model_linestyles(ds, mdl_list)

    for i, var in enumerate(var_list):
        units = ds[var].attrs["units"]
        y_min, y_max = np.inf, -np.inf

        for j, exp in enumerate(exp_list):
            ax = axs[i, j]
            da = ds[var].sel(experiment=exp, model=mdl_list)

            if delta:
                baseline_year = 2015 if "ssp" in exp else 1850
                da = da - da.sel(time=baseline_year)

            for mdl, color in zip(mdl_list, colors):
                ax.plot(
                    da.time,
                    da.sel(model=mdl),
                    label=mdl,
                    linewidth=0.5,
                    color=color,
                    linestyle=linestyles[mdl],
                )

            if mean_std:
                plot_multi_model_mean_std(ax, da)

            vmin, vmax = float(da.min(skipna=True)), float(da.max(skipna=True))
            if np.isfinite(vmin):
                y_min = min(y_min, vmin)
            if np.isfinite(vmax):
                y_max = max(y_max, vmax)

            if i == 0:
                ax.set_title(exp)

        set_shared_ylim(axs[i, :], y_min, y_max)
        for ax in axs[i, 1:]:
            ax.tick_params(axis="y", labelleft=False)

        prefix = "Δ" if delta else ""
        axs[i, 0].set_ylabel(f"{prefix}{var} ({units})")

    # Single figure-level legend at the bottom
    handles, labels = axs[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncol=5, frameon=False)

    if save_path is not None:
        fig.savefig(save_path)
